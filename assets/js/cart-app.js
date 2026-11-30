(function () {
  const money = value => `Rp ${Number(value || 0).toLocaleString("id-ID")}`;
  let cart = { items: [], subtotal: 0 };
  const text = (id, value) => { const node = document.getElementById(id); if (node) node.textContent = value; };
  const message = value => text("cartMessage", value);
  async function load() {
    if (!window.authApi.user()) { location.href = "../pages/login.html"; return; }
    try { cart = (await apiFetch("/cart")).data; render(); }
    catch (error) { message(error.message || "Keranjang gagal dimuat"); }
  }
  function render() {
    const list = document.getElementById("cartItemsList"); if (!list) return;
    const items = cart.items || []; list.replaceChildren();
    document.getElementById("emptyCartState")?.classList.toggle("hidden", items.length > 0);
    items.forEach(item => {
      const row = document.createElement("div"); row.className = "flex flex-wrap items-center justify-between gap-3 border-b py-4";
      const name = document.createElement("strong"); name.textContent = item.name || "Produk";
      const subtotal = document.createElement("span"); subtotal.textContent = money(item.subtotal);
      const qty = document.createElement("input"); qty.type = "number"; qty.min = "1"; qty.value = item.quantity; qty.className = "w-20 rounded border p-2"; qty.setAttribute("aria-label", `Jumlah ${item.name}`);
      qty.addEventListener("change", () => mutate(`/cart/items/${item.cart_item_id}`, "PUT", { quantity: Math.max(1, Number(qty.value) || 1) }));
      const remove = document.createElement("button"); remove.type = "button"; remove.textContent = "Hapus"; remove.addEventListener("click", () => mutate(`/cart/items/${item.cart_item_id}`, "DELETE"));
      row.append(name, qty, subtotal, remove); list.append(row);
    });
    const subtotal = Number(cart.subtotal || 0), shipping = subtotal < 250000 && items.length ? 15000 : 0;
    text("cartSubtotal", money(subtotal)); text("shippingCost", shipping ? money(shipping) : "GRATIS"); text("cartTotal", money(subtotal + shipping));
    text("shippingProgress", subtotal.toLocaleString("id-ID")); text("cartHeaderCountLabel", `(${items.reduce((sum, item) => sum + Number(item.quantity), 0)} Item)`);
    const bar = document.getElementById("shippingBar"); if (bar) bar.style.width = `${Math.min(100, subtotal / 250000 * 100)}%`;
    window.dispatchEvent(new Event("cartUpdated"));
  }
  async function mutate(path, method, body) {
    try { await apiFetch(path, { method, body }); await load(); window.updateCartCount?.(); }
    catch (error) { message(error.message || "Perubahan gagal"); }
  }
  document.addEventListener("DOMContentLoaded", () => {
    load(); document.getElementById("clearCartBtn")?.addEventListener("click", () => mutate("/cart", "DELETE"));
    document.getElementById("checkoutForm")?.addEventListener("submit", async event => {
      event.preventDefault(); const button = event.currentTarget.querySelector('[type="submit"]'); button.disabled = true;
      try {
        const result = await apiFetch("/cart/checkout", { method: "POST", idempotencyKey: crypto.randomUUID(), body: { shipping_address: document.getElementById("shippingAddress").value.trim(), payment_method: document.getElementById("paymentMethod").value } });
        message(`Pesanan berhasil: ${result.data.transaction_code}`); await load();
      } catch (error) { message(error.message || "Checkout gagal"); }
      finally { button.disabled = false; }
    });
  });
})();
