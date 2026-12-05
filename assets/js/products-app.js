let allProducts=[]; let filteredProducts=[];
const rupiah=window.formatRupiah||((v)=>`Rp ${Number(v||0).toLocaleString("id-ID")}`);
const debounce=(fn,wait=250)=>{let t;return(...args)=>{clearTimeout(t);t=setTimeout(()=>fn(...args),wait);};};
async function loadProducts(){try{const result=await apiFetch("/products",{auth:false});allProducts=result.data||[];}catch(error){allProducts=[];toast(error.message||"Produk gagal dimuat");}filterProducts();}
function productCard(p){
  const card=document.createElement("article");
  card.className="bg-surface-container-lowest rounded-xl overflow-hidden shadow-sm hover:shadow-lg hover:-translate-y-1 transition-all duration-300 flex flex-col";
  const stock=Number(p.stock||0);
  const discount=Number(p.discount_percentage||0);
  const hasDiscount=discount>0;
  const finalPrice=hasDiscount?Math.round(p.price*(1-discount/100)):p.price;
  const imgWrap=document.createElement("div"); imgWrap.className="relative aspect-square bg-surface-container overflow-hidden";
  const img=document.createElement("img");
  img.src=p.image_url||""; img.alt=p.name||"Produk"; img.loading="lazy";
  img.className="w-full h-full object-cover";
  img.onerror=()=>{img.replaceWith(Object.assign(document.createElement("div"),{className:"w-full h-full flex items-center justify-center"},(function(){const i=document.createElement("span");i.className="material-symbols-outlined text-4xl text-outline-variant";i.textContent="coffee";return i;})()))};
  imgWrap.append(img);
  if(hasDiscount){const badge=document.createElement("span");badge.className="absolute top-3 left-3 px-2 py-0.5 rounded-full bg-error text-on-error text-[10px] font-bold";badge.textContent=`-${discount}%`;imgWrap.append(badge);}
  if(stock<=0){const badge=document.createElement("span");badge.className="absolute top-3 right-3 px-2 py-0.5 rounded-full bg-espresso-dark/80 text-latte-foam text-[10px] font-bold";badge.textContent="Stok Habis";imgWrap.append(badge);}
  const body=document.createElement("div"); body.className="p-4 flex flex-col gap-1.5 flex-1";
  const name=document.createElement("h3"); name.className="text-sm font-bold text-espresso-dark line-clamp-1"; name.textContent=p.name||"Produk";
  const meta=document.createElement("p"); meta.className="text-[11px] text-on-surface-variant line-clamp-2"; meta.textContent=[p.origin,p.roast_level,p.process].filter(Boolean).join(" • ")||"Kopi specialty kurasi";
  const foot=document.createElement("div"); foot.className="mt-auto pt-2 flex items-end justify-between gap-2";
  const priceWrap=document.createElement("div");
  const price=document.createElement("p"); price.className="text-sm font-extrabold text-primary"; price.textContent=rupiah(finalPrice);
  priceWrap.append(price);
  if(hasDiscount&&p.original_price){const orig=document.createElement("p");orig.className="text-[11px] text-on-surface-variant line-through";orig.textContent=rupiah(p.original_price);priceWrap.append(orig);}
  const button=document.createElement("button");
  button.className="px-3 py-2 rounded-lg text-xs font-bold flex items-center gap-1 transition-colors "+(stock>0?"bg-primary text-on-primary hover:bg-roast-deep":"bg-surface-container text-outline-variant cursor-not-allowed");
  button.disabled=stock<=0;
  button.innerHTML='<span class="material-symbols-outlined text-[14px]">add_shopping_cart</span>';
  button.setAttribute("aria-label",`Tambah ${p.name} ke keranjang`);
  button.addEventListener("click",()=>addToCart(p.id));
  foot.append(priceWrap,button);
  body.append(name,meta,foot);
  card.append(imgWrap,body);
  return card;
}
function renderProducts(){const grid=document.getElementById("productsGrid"),empty=document.getElementById("emptyState"),count=document.getElementById("resultCount");if(!grid)return;if(count)count.textContent=filteredProducts.length;empty?.classList.toggle("hidden",!!filteredProducts.length);grid.replaceChildren();filteredProducts.forEach((p)=>grid.append(productCard(p)));}
function filterProducts(){const q=(document.getElementById("searchInput")?.value||"").toLowerCase().trim(),sort=document.getElementById("sortSelect")?.value||"default",stock=document.getElementById("stockFilter")?.value||"all";filteredProducts=allProducts.filter(p=>(!q||`${p.name||""} ${p.description||""}`.toLowerCase().includes(q))&&(stock==="all"||Number(p.stock||0)>0));if(sort==="price-low")filteredProducts.sort((a,b)=>a.price-b.price);if(sort==="price-high")filteredProducts.sort((b,a)=>b.price-a.price);if(sort==="name-asc")filteredProducts.sort((a,b)=>a.name.localeCompare(b.name));if(sort==="name-desc")filteredProducts.sort((b,a)=>b.name.localeCompare(a.name));renderProducts();}
async function addToCart(id){if(!window.authApi.user()){location.href="../pages/login.html";return;}try{await apiFetch("/cart/add",{method:"POST",body:{product_id:Number(id),quantity:1}});window.updateCartCount?.();toast("Produk ditambahkan ke keranjang");}catch(error){toast(error.message||"Gagal menambahkan produk");}}
function toast(text){const el=document.getElementById("productMessage")||document.createElement("p");el.id="productMessage";el.setAttribute("role","status");el.textContent=text;if(!el.isConnected)document.getElementById("productsGrid")?.before(el);}
document.addEventListener("DOMContentLoaded",()=>{loadProducts();["searchInput","sortSelect","stockFilter"].forEach(id=>document.getElementById(id)?.addEventListener(id==="searchInput"?"input":"change",debounce(filterProducts)));["resetFiltersBtn","resetEmptyBtn"].forEach(id=>document.getElementById(id)?.addEventListener("click",()=>{["searchInput","sortSelect","stockFilter"].forEach((key)=>{const el=document.getElementById(key);if(el)el.value=key==="sortSelect"?"default":"all";});const q=document.getElementById("searchInput");if(q)q.value="";filterProducts();}));});
