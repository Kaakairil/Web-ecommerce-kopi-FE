#!/usr/bin/env python3
"""Convert the legacy MariaDB dump into Supabase products/stocks CSV files."""
import csv
import re
import sys
from pathlib import Path
from urllib.parse import quote, urlsplit, urlunsplit


def extract_rows(sql: str, table: str):
    match = re.search(
        rf"INSERT INTO `{re.escape(table)}`\s*\((.*?)\)\s*VALUES\s*(.*?);",
        sql,
        flags=re.IGNORECASE | re.DOTALL,
    )
    if not match:
        return []
    columns = re.findall(r"`([^`]+)`", match.group(1))
    text = match.group(2)
    rows, i = [], 0
    while i < len(text):
        while i < len(text) and text[i] not in "(":
            i += 1
        if i == len(text):
            break
        i += 1
        row, value, quoted, escaped = [], [], False, False
        while i < len(text):
            char = text[i]
            if escaped:
                value.append({"n": "\n", "r": "\r", "t": "\t", "0": "\0"}.get(char, char))
                escaped = False
            elif char == "\\" and quoted:
                escaped = True
            elif char == "'":
                if quoted and i + 1 < len(text) and text[i + 1] == "'":
                    value.append("'")
                    i += 1
                else:
                    quoted = not quoted
            elif char == "," and not quoted:
                row.append("".join(value).strip())
                value = []
            elif char == ")" and not quoted:
                row.append("".join(value).strip())
                i += 1
                break
            else:
                value.append(char)
            i += 1
        if len(row) != len(columns):
            raise ValueError(f"{table}: parsed {len(row)} values; expected {len(columns)}")
        rows.append(dict(zip(columns, (None if v.upper() == "NULL" else v for v in row))))
    return rows


def bigint_value(value):
    if value is None:
        return None
    return str(int(float(value)))


def boolean_value(value):
    if value in ("0", "false", "False"):
        return "false"
    try:
        if int(value) > 0:
            return "true"
    except (TypeError, ValueError):
        if value in ("true", "True"):
            return "true"
    raise ValueError(f"Invalid boolean value: {value!r}")


def add_missing_product_stocks(products, stocks):
    stock_by_id = {row["product_id"]: row for row in stocks}
    next_id = max((int(row["id"]) for row in stocks if row.get("id")), default=0) + 1
    for product in products:
        if product["id"] not in stock_by_id:
            stock_by_id[product["id"]] = {
                "id": str(next_id),
                "product_id": product["id"],
                "quantity": "0",
                "min_stock": "10",
                "last_restock": None,
                "created_at": product.get("created_at"),
                "updated_at": product.get("updated_at"),
            }
            next_id += 1
    return list(stock_by_id.values())


def storage_image_url(image_url, bucket_url, project_root):
    if not bucket_url or not image_url or not image_url.startswith("img/products/"):
        return image_url
    local_path = project_root / image_url
    if not local_path.is_file():
        raise FileNotFoundError(f"Missing local product image: {local_path}")
    parts = urlsplit(bucket_url.rstrip("/"))
    if parts.scheme != "https" or not parts.netloc:
        raise ValueError("Storage bucket URL must be an absolute HTTPS URL")
    object_path = "products/" + image_url.removeprefix("img/products/")
    encoded_path = quote(object_path, safe="/")
    return urlunsplit((parts.scheme, parts.netloc, parts.path.rstrip("/") + "/" + encoded_path, "", ""))


def main():
    args = sys.argv[1:]
    source = Path(args[0] if args else r"C:\Users\ASUS\Downloads\ecommerce_kopi.sql")
    output = Path(args[1] if len(args) > 1 else "supabase-import")
    bucket_url = args[2] if len(args) > 2 else None
    sql = source.read_text(encoding="utf-8", errors="replace")
    project_root = Path(__file__).resolve().parents[1]
    products, stocks = extract_rows(sql, "products"), extract_rows(sql, "stocks")
    for product in products:
        product["price"] = bigint_value(product.get("price"))
        for field in ("is_available", "is_featured", "is_discounted"):
            product[field] = boolean_value(product.get(field))
        product["image_url"] = storage_image_url(product.get("image_url"), bucket_url, project_root)
    stocks = add_missing_product_stocks(products, extract_rows(sql, "stocks"))
    if not products:
        raise SystemExit("No products rows found in SQL dump")
    output.mkdir(parents=True, exist_ok=True)
    product_fields = ["id", "name", "description", "price", "original_price", "category", "image_url", "is_available", "weight", "type", "origin", "process", "roast_level", "flavor_notes", "brewing_methods", "specifications", "grade", "certification", "is_featured", "is_discounted", "discount_percentage", "sold_count", "rating", "review_count", "created_at", "updated_at"]
    stock_fields = ["id", "product_id", "quantity", "min_stock", "last_restock", "created_at", "updated_at"]
    for name, rows, fields in [("products.csv", products, product_fields), ("stocks.csv", stocks, stock_fields)]:
        with (output / name).open("w", newline="", encoding="utf-8-sig") as handle:
            writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
            writer.writeheader()
            for row in rows:
                writer.writerow({key: row.get(key) for key in fields})
    image_files = project_root / "img"
    missing = [row["image_url"] for row in products if row.get("image_url") and row["image_url"].startswith("img/") and not (project_root / row["image_url"]).is_file()]
    print(f"Prepared {len(products)} products and {len(stocks)} stock rows in {output.resolve()}")
    print("Import products.csv first, then stocks.csv; inspect duplicate IDs before importing into a non-empty project.")
    print("Legacy users, carts, transactions, and password hashes were intentionally excluded.")
    if bucket_url:
        print(f"Mapped local product images to public Storage URLs under {bucket_url.rstrip('/')}/products/; upload files separately.")
    if missing:
        print(f"Missing local product images: {len(missing)} (see image_url values in products.csv)")


if __name__ == "__main__":
    main()
