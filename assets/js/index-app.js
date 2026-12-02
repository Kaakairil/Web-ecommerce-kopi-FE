async function loadFeaturedProducts(){
 const mount=document.getElementById("productsPreview"); if(!mount)return;
 const rupiah=window.formatRupiah||((v)=>`Rp ${Number(v||0).toLocaleString("id-ID")}`);
 try {
  const {data=[]}=await apiFetch("/products",{auth:false});
  mount.replaceChildren();
  data.slice(0,3).forEach((p)=>{
   const discount=Number(p.discount_percentage||0);
   const finalPrice=discount>0?Math.round(p.price*(1-discount/100)):p.price;
   const card=document.createElement("article");
   card.className="bg-surface-container-lowest rounded-xl overflow-hidden shadow-sm hover:shadow-lg hover:-translate-y-1 transition-all duration-300 flex flex-col";
   const imgWrap=document.createElement("div");imgWrap.className="relative aspect-square bg-surface-container overflow-hidden";
   const img=document.createElement("img");img.src=p.image_url||"";img.alt=p.name||"Produk";img.loading="lazy";img.className="w-full h-full object-cover";
   imgWrap.append(img);
   if(discount>0){const badge=document.createElement("span");badge.className="absolute top-3 left-3 px-2 py-0.5 rounded-full bg-error text-on-error text-[10px] font-bold";badge.textContent=`-${discount}%`;imgWrap.append(badge);}
   const body=document.createElement("div");body.className="p-4 flex flex-col gap-1.5 flex-1";
   const name=document.createElement("h3");name.className="text-sm font-bold text-espresso-dark";name.textContent=p.name||"Produk";
   const meta=document.createElement("p");meta.className="text-[11px] text-on-surface-variant line-clamp-2";meta.textContent=[p.origin,p.roast_level].filter(Boolean).join(" • ")||"Kopi specialty kurasi";
   const price=document.createElement("p");price.className="mt-auto pt-2 text-sm font-extrabold text-primary";price.textContent=rupiah(finalPrice);
   body.append(name,meta,price);
   card.append(imgWrap,body);
   mount.append(card);
  });
 } catch { mount.textContent="Produk belum dapat dimuat. Coba kembali nanti."; }
}
document.addEventListener("DOMContentLoaded",loadFeaturedProducts);
