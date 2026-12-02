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
  // crypto.randomUUID() requires a secure context (https or localhost).
  // Plain-http LAN deploys throw — fall back to Math.random v4.
  function idempotencyKey() {
    if (typeof crypto !== "undefined" && typeof crypto.randomUUID === "function") {
      try { return crypto.randomUUID(); } catch (e) { /* insecure context */ }
    }
    return "xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx".replace(/[xy]/g, function (c) {
      var r = Math.random() * 16 | 0;
      return (c === "x" ? r : (r & 0x3 | 0x8)).toString(16);
    });
  }
  async function loadSnapJs(snapJsUrl, clientKey) {
    if (window.snap) return;
    await new Promise((resolve, reject) => {
      const script = document.createElement("script");
      script.src = snapJsUrl;
      script.setAttribute("data-client-key", clientKey);
      script.onload = resolve;
      script.onerror = () => reject(new Error("snap.js gagal dimuat"));
      document.head.append(script);
    });
  }
  async function pollStatus(orderId) {
    const deadline = Date.now() + 30000;
    while (Date.now() < deadline) {
      try {
        const { data } = await apiFetch(`/payments/status?order_id=${encodeURIComponent(orderId)}`);
        if (data.status !== "pending") return data.status;
      } catch (error) { /* webhook may lag; keep polling */ }
      await new Promise(resolve => setTimeout(resolve, 1000));
    }
    return "pending";
  }
  async function payWithSnap(order) {
    const config = (await apiFetch("/")).data.payment;
    if (!config.configured) { message(`Pesanan berhasil: ${order.transaction_code}`); return; }
    await loadSnapJs(config.snap_js, config.client_key);
    message("Menunggu pembayaran...");
    let outcome = "closed";
    try {
      outcome = await new Promise((resolve, reject) => {
        window.snap.pay(order.snap_token, {
          onSuccess: () => resolve("paid"),
          onPending: () => resolve("pending"),
          onError: () => reject(new Error("Pembayaran gagal diproses Midtrans")),
          onClose: () => resolve("closed"),
        });
      });
    } catch (error) { message(error.message || "Pembayaran gagal"); return; }
    if (outcome === "paid") {
      // Poll anyway: FE must not claim paid while the BE (webhook) says pending.
      const status = await pollStatus(order.transaction_code);
      message(status === "paid" ? `Pembayaran berhasil: ${order.transaction_code}` : `Pembayaran diproses: ${order.transaction_code}`);
      return;
    }
    if (outcome === "closed") {
      message("Popup ditutup — memeriksa status pembayaran...");
      const status = await pollStatus(order.transaction_code);
      message(status === "paid" ? `Pembayaran berhasil: ${order.transaction_code}` : `Pesanan ${order.transaction_code} menunggu pembayaran.`);
      return;
    }
    const status = await pollStatus(order.transaction_code);
    message(status === "paid" ? `Pembayaran berhasil: ${order.transaction_code}` : `Status pesanan ${order.transaction_code}: ${status}.`);
  }

  document.addEventListener("DOMContentLoaded", () => {
    load(); document.getElementById("clearCartBtn")?.addEventListener("click", () => mutate("/cart", "DELETE"));
    document.getElementById("checkoutForm")?.addEventListener("submit", async event => {
      event.preventDefault(); const button = event.currentTarget.querySelector('[type="submit"]'); button.disabled = true;
      try {
        const result = await apiFetch("/cart/checkout", { method: "POST", idempotencyKey: idempotencyKey(), body: { shipping_address: document.getElementById("shippingAddress").value.trim(), payment_method: document.getElementById("paymentMethod").value } });
        if (result.data.payment_required && result.data.snap_token) {
          await payWithSnap(result.data);
        } else if (result.data.snap_error) {
          message(`Pesanan ${result.data.transaction_code} dibuat — mencoba lagi pembayaran...`);
          try {
            const retry = await apiFetch("/payments/retry-token", { method: "POST", body: { transaction_code: result.data.transaction_code } });
            await payWithSnap(retry.data);
          } catch (retryError) { message(`Pesanan ${result.data.transaction_code} menunggu pembayaran — coba lagi nanti.`); }
        } else {
          message(`Pesanan berhasil: ${result.data.transaction_code}`);
        }
        await load();
      } catch (error) { message(error.message || "Checkout gagal"); }
      finally { button.disabled = false; }
    });
  });
})();
