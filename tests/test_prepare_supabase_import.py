import importlib.util
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).parents[1] / "tools" / "prepare_supabase_import.py"
spec = importlib.util.spec_from_file_location("prepare_supabase_import", SCRIPT)
prepare = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prepare)


class ImageUrlTests(unittest.TestCase):
    def test_bigint_prices_are_written_as_integers(self):
        self.assertEqual(prepare.bigint_value("120000.00"), "120000")
        self.assertEqual(prepare.bigint_value("70000"), "70000")

    def test_boolean_values_use_postgres_literals(self):
        self.assertEqual(prepare.boolean_value("1"), "true")
        self.assertEqual(prepare.boolean_value("0"), "false")
        self.assertEqual(prepare.boolean_value("20"), "true")

    def test_boolean_value_rejects_unexpected_input(self):
        with self.assertRaisesRegex(ValueError, "Invalid boolean value"):
            prepare.boolean_value("invalid")

    def test_missing_product_stock_gets_a_fresh_bigint_id(self):
        products = [{"id": "24", "created_at": "2025-12-24", "updated_at": "2025-12-24"}]
        stocks = [{"id": "31", "product_id": "54", "quantity": "100"}]
        result = prepare.add_missing_product_stocks(products, stocks)
        self.assertEqual(result[-1]["id"], "32")
        self.assertEqual(result[-1]["product_id"], "24")

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / "img" / "products").mkdir(parents=True)
        (self.root / "img" / "products" / "gayo roast.jpeg").write_bytes(b"image")

    def tearDown(self):
        self.temp.cleanup()

    def test_maps_existing_local_path_and_escapes_object_name(self):
        url = prepare.storage_image_url(
            "img/products/gayo roast.jpeg",
            "https://abc.supabase.co/storage/v1/object/public/product-images",
            self.root,
        )
        self.assertEqual(url, "https://abc.supabase.co/storage/v1/object/public/product-images/products/gayo%20roast.jpeg")

    def test_without_bucket_keeps_legacy_path(self):
        self.assertEqual(prepare.storage_image_url("img/products/gayo roast.jpeg", None, self.root), "img/products/gayo roast.jpeg")

    def test_preserves_external_url(self):
        external = "https://images.example/item.jpg"
        self.assertEqual(prepare.storage_image_url(external, "https://abc.supabase.co/storage/v1/object/public/product-images", self.root), external)

    def test_missing_local_file_fails(self):
        with self.assertRaisesRegex(FileNotFoundError, "Missing local product image"):
            prepare.storage_image_url("img/products/missing.jpeg", "https://abc.supabase.co/storage/v1/object/public/product-images", self.root)


if __name__ == "__main__":
    unittest.main()
