async function loadFeaturedProducts() {
 const mount=document.getElementById("productsPreview"); if(!mount)return;
 try { const {data=[]}=await apiFetch("/products",{auth:false}); mount.replaceChildren(); data.slice(0,3).forEach((p)=>{const card=document.createElement("article");card.className="col-md-6 col-lg-4 product-card p-4";const name=document.createElement("h3");name.textContent=p.name;const desc=document.createElement("p");desc.textContent=p.description||"Kopi specialty";const price=document.createElement("p");price.textContent=(window.formatRupiah||((v)=>`Rp ${Number(v||0).toLocaleString("id-ID")}`))(p.price);card.append(name,desc,price);mount.append(card);}); } catch { mount.textContent="Produk belum dapat dimuat. Coba kembali nanti."; }
}
document.addEventListener("DOMContentLoaded",loadFeaturedProducts);
