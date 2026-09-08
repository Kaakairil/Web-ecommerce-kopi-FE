const API_URL = window.API_BASE || "http://127.0.0.1:5000/api";
let allProducts = [];
let filteredProducts = [];
const rupiah =
  window.formatRupiah ||
  ((value) => `Rp ${Number(value || 0).toLocaleString("id-ID")}`);
const readCart =
  window.getCart ||
  (() => {
    try {
      return JSON.parse(localStorage.getItem("cart") || "[]");
    } catch {
      return [];
    }
  });
const writeCart =
  window.setCart ||
  ((cart) => {
    localStorage.setItem("cart", JSON.stringify(cart));
    window.dispatchEvent(new Event("cartUpdated"));
  });

const debounce = (fn, wait = 250) => {
  let t;
  return (...args) => {
    clearTimeout(t);
    t = setTimeout(() => fn(...args), wait);
  };
};

function loadLocalProducts() {
  return [
    {
      id: 1,
      name: "Aceh Gayo Anaerobic Natural",
      description: "Single origin Aceh Gayo dengan profil fruity dan manis.",
      price: 98000,
      unit: "200g",
      image_url: "img/story.jpg",
    },
    {
      id: 2,
      name: "Toraja Sapan Washed",
      description: "Medium roast dengan body seimbang dan clean finish.",
      price: 89000,
      unit: "200g",
      image_url: "img/story.jpg",
    },
    {
      id: 3,
      name: "Bali Kintamani Honey",
      description: "Light roast dengan notes citrus dan floral.",
      price: 105000,
      unit: "200g",
      image_url: "img/story.jpg",
    },
  ];
}

async function loadProducts() {
  const grid = document.getElementById("productsGrid");
  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), 2000);
  try {
    const res = await fetch(`${API_URL}/products`, {
      signal: controller.signal,
    });
    const json = await res.json();
    allProducts = json.data || loadLocalProducts();
  } catch {
    allProducts = loadLocalProducts();
  } finally {
    clearTimeout(timeout);
  }
  filteredProducts = [...allProducts];
  renderProducts();
}

function renderProducts() {
  const grid = document.getElementById("productsGrid");
  const emptyState = document.getElementById("emptyState");
  const resultCount = document.getElementById("resultCount");
  if (!grid) return;
  if (resultCount) resultCount.textContent = filteredProducts.length;
  if (!filteredProducts.length) {
    grid.innerHTML = "";
    emptyState?.classList.remove("d-none");
    return;
  }
  emptyState?.classList.add("d-none");
  grid.innerHTML = filteredProducts
    .map((p) => {
      const meta = window.productMeta
        ? window.productMeta(p)
        : {
            origin: "Nusantara",
            roast: "Medium",
            process: "Fresh Roast",
            notes: ["Caramel"],
            meter: 60,
          };
      return `<div class="col-md-6 col-lg-4"><div class="product-card h-100 overflow-hidden"><img class="product-img" src="${window.productImage ? window.productImage(p) : p.image_url || "img/story.jpg"}" alt="${p.name || "Produk"}" onerror="this.src='img/story.jpg'"/><div class="p-4"><div class="d-flex flex-wrap gap-2 mb-2"><span class="chip chip-gold">${meta.origin}</span><span class="chip chip-green">${meta.process}</span></div><h3 class="h5 mb-2">${p.name}</h3><div class="roast-meter mb-3"><span style="width:${meta.meter}%"></span></div><p class="text-muted small mb-3">${(p.description || "Kopi specialty kurasi").slice(0, 90)}</p><div class="d-flex flex-wrap gap-2 mb-3">${meta.notes.map((n) => `<span class="chip">${n}</span>`).join("")}</div><div class="d-flex align-items-end justify-content-between"><div><div class="price fs-5">${rupiah(p.price)}</div><small class="text-muted">${p.unit || "per item"}</small></div><button class="btn btn-primary btn-sm add-to-cart-btn" data-id="${p.id}">Tambah</button></div></div></div></div>`;
    })
    .join("");
  document
    .querySelectorAll(".add-to-cart-btn")
    .forEach((btn) =>
      btn.addEventListener("click", () => addToCart(btn.dataset.id)),
    );
}

function filterProducts() {
  const q = (document.getElementById("searchInput")?.value || "")
    .toLowerCase()
    .trim();
  const sort = document.getElementById("sortSelect")?.value || "default";
  const stock = document.getElementById("stockFilter")?.value || "all";
  filteredProducts = allProducts.filter((p) => {
    const hay = `${p.name || ""} ${p.description || ""}`.toLowerCase();
    const okStock = stock === "all" || Number(p.stock || 1) > 0;
    return (!q || hay.includes(q)) && okStock;
  });
  if (sort === "price-low") filteredProducts.sort((a, b) => a.price - b.price);
  if (sort === "price-high") filteredProducts.sort((a, b) => b.price - a.price);
  if (sort === "name-asc")
    filteredProducts.sort((a, b) => a.name.localeCompare(b.name));
  if (sort === "name-desc")
    filteredProducts.sort((a, b) => b.name.localeCompare(a.name));
  renderProducts();
}

function addToCart(id) {
  const product = allProducts.find((p) => String(p.id) === String(id));
  if (!product) return;
  const cart = readCart();
  const item = cart.find((x) => String(x.id) === String(product.id));
  if (item) item.quantity = Number(item.quantity || 1) + 1;
  else
    cart.push({
      id: product.id,
      name: product.name,
      price: product.price,
      unit: product.unit,
      image_url: product.image_url,
      quantity: 1,
    });
  writeCart(cart);
  toast(`${product.name} ditambah`);
}

function toast(message) {
  let el = document.querySelector(".toast-koma");
  if (!el) {
    el = document.createElement("div");
    el.className = "toast-koma";
    document.body.appendChild(el);
  }
  el.textContent = message;
  el.classList.add("show");
  clearTimeout(el._t);
  el._t = setTimeout(() => el.classList.remove("show"), 1800);
}

document.addEventListener("DOMContentLoaded", () => {
  loadProducts();
  ["searchInput", "sortSelect", "stockFilter"].forEach((id) =>
    document
      .getElementById(id)
      ?.addEventListener(
        id === "searchInput" ? "input" : "change",
        debounce(filterProducts),
      ),
  );
  document.getElementById("resetFiltersBtn")?.addEventListener("click", () => {
    document.getElementById("searchInput").value = "";
    document.getElementById("sortSelect").value = "default";
    document.getElementById("stockFilter").value = "all";
    filterProducts();
  });
  document.getElementById("resetEmptyBtn")?.addEventListener("click", () => {
    document.getElementById("searchInput").value = "";
    document.getElementById("sortSelect").value = "default";
    document.getElementById("stockFilter").value = "all";
    filterProducts();
  });
});
