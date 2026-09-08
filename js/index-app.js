const API_URL = window.API_BASE || "http://127.0.0.1:5000/api";

async function loadFeaturedProducts() {
  const mount = document.getElementById("productsPreview");
  if (!mount) return;
  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), 2000);
  try {
    const res = await fetch(`${API_URL}/products`, {
      signal: controller.signal,
    });
    const json = await res.json();
    const products = (json.data || []).slice(0, 3);
    if (!products.length) throw new Error("No products returned");
    mount.innerHTML = products.length
      ? products.map(renderProductCard).join("")
      : `<div class="col-12 text-center text-muted">Belum ada produk</div>`;
    bindPreviewActions();
  } catch {
    const fallback = [
      {
        id: 1,
        name: "Aceh Gayo Anaerobic Natural",
        description: "Black tea, honey, brown sugar",
        price: 98000,
        unit: "200g",
        image_url: "img/products/gayo_roast.jpeg",
      },
      {
        id: 2,
        name: "Toraja Sapan Washed",
        description: "Dark cherry, spices, cocoa",
        price: 125000,
        unit: "200g",
        image_url: "img/products/toraja_roast.jpeg",
      },
      {
        id: 3,
        name: "Bali Kintamani Honey",
        description: "Citrus, jasmine, caramel",
        price: 105000,
        unit: "200g",
        image_url: "img/products/kintamani_roast.jpeg",
      },
    ];
    mount.innerHTML = fallback.map(renderProductCard).join("");
  } finally {
    clearTimeout(timeout);
  }
}

function renderProductCard(product) {
  const meta = window.productMeta
    ? window.productMeta(product)
    : {
        origin: "Nusantara",
        roast: "Medium",
        process: "Fresh Roast",
        notes: ["Caramel"],
        meter: 60,
      };
  const notes = meta.notes
    .map((n) => `<span class="chip">${n}</span>`)
    .join(" ");
  return `<div class="col-md-6 col-lg-4"><div class="product-card h-100 overflow-hidden"><img class="product-img" src="${window.productImage ? window.productImage(product) : product.image_url || "img/story.jpg"}" alt="${product.name || "Produk"}" onerror="this.src='img/story.jpg'"/><div class="p-4"><div class="d-flex flex-wrap gap-2 mb-2"><span class="chip chip-gold">${meta.origin}</span><span class="chip chip-green">${meta.process}</span></div><h3 class="h5 mb-2">${product.name || "Produk"}</h3><div class="roast-meter mb-3"><span style="width:${meta.meter}%"></span></div><p class="text-muted small mb-3">${(product.description || "Kopi specialty kurasi").slice(0, 88)}</p><div class="d-flex flex-wrap gap-2 mb-3">${notes}</div><div class="d-flex align-items-end justify-content-between"><div><div class="price fs-5">${formatRupiah(product.price)}</div><small class="text-muted">${product.unit || "per item"}</small></div><a class="btn btn-primary btn-sm" href="products.html">Lihat</a></div></div></div></div>`;
}

function bindPreviewActions() {}

document.addEventListener("DOMContentLoaded", () => {
  loadFeaturedProducts();
});
