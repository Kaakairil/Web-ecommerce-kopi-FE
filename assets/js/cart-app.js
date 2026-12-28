(function () {
  const money = value => `Rp ${Number(value || 0).toLocaleString("id-ID")}`;
  let cart = { items: [], subtotal: 0 }, loaded = false;
  const { el, photo, stepper, toast, errorText } = window.komaUI;
  const debounce = (fn, wait) => { let timer; return (...args) => { clearTimeout(timer); timer = setTimeout(() => fn(...args), wait); }; };
  const text = (id, value) => { const node = document.getElementById(id); if (node) node.textContent = value; };
  const message = (value, isError = false) => {
    const node = document.getElementById("cartMessage"); if (!node) return;
    node.textContent = value; node.classList.toggle("text-error", isError); node.classList.toggle("text-tertiary", !isError);
  };
  async function load() {
    if (!window.authApi.user()) { location.href = "../pages/login.html"; return; }
    try { cart = (await apiFetch("/cart")).data; }
    catch (error) {
      // Rows already on screen stay; only a first load has nothing to show.
      if (loaded) message(errorText(error, "Keranjang gagal dimuat"), true); else showLoadError(error);
      return;
    }
    render();
    if (!loaded) { loaded = true; document.querySelector('#checkoutForm [type="submit"]').disabled = false; }
  }
  function showLoadError(error) {
    const list = document.getElementById("cartItemsList"), box = el("div", "cart-row__error"), retry = el("button", "btn btn--line", "Coba lagi");
    retry.type = "button"; retry.addEventListener("click", () => { retry.disabled = true; text("shippingHint", "Memuat keranjang..."); load(); });
    box.append(el("p", "", errorText(error, "Keranjang gagal dimuat")), retry);
    list.replaceChildren(box); list.setAttribute("aria-busy", "false"); text("shippingHint", "Keranjang belum dapat dimuat."); text("cartCount", "-");
  }
  function render() {
    const list = document.getElementById("cartItemsList"); if (!list) return;
    const items = cart.items || []; list.replaceChildren(); list.setAttribute("aria-busy", "false");
    document.getElementById("emptyCartState")?.classList.toggle("hidden", items.length > 0);
    items.forEach(item => {
      const row = el("div", "cart-row"); row.dataset.itemId = item.cart_item_id;
      const info = el("div", "cart-row__info");
      info.append(el("strong", "", item.name || "Produk"), el("span", "", `${money(item.price)} per item`));
      const qty = stepper(item.quantity, 999, debounce(quantity => mutate(`/cart/items/${item.cart_item_id}`, "PUT", { quantity }), 350), item.name);
      const remove = el("button", "cart-row__remove", "Hapus"); remove.type = "button"; remove.setAttribute("aria-label", `Hapus ${item.name}`);
      remove.addEventListener("click", async () => {
        remove.disabled = true; row.classList.add("is-leaving");
        if (!await mutate(`/cart/items/${item.cart_item_id}`, "DELETE")) { row.classList.remove("is-leaving"); remove.disabled = false; }
      });
      row.append(photo(item, "cart-row__img"), info, qty, el("strong", "cart-row__subtotal", money(item.subtotal)), remove); list.append(row);
    });
    const subtotal = Number(cart.subtotal || 0), shipping = subtotal < 250000 && items.length ? 15000 : 0;
    text("cartSubtotal", money(subtotal)); text("shippingCost", shipping ? money(shipping) : "GRATIS"); text("cartTotal", money(subtotal + shipping));
    text("shippingProgress", subtotal.toLocaleString("id-ID")); const count = items.reduce((sum, item) => sum + Number(item.quantity), 0);
    text("cartHeaderCountLabel", `(${count} Item)`); text("cartCount", count); // same answer feeds the header badge
    const bar = document.getElementById("shippingBar"); if (bar) bar.style.transform = `scaleX(${Math.min(1, subtotal / 250000)})`;
    text("shippingHint", !items.length ? "Belanja Rp 250.000 untuk gratis ongkir." : subtotal >= 250000 ? "Pesanan ini gratis ongkir." : `Tambah ${money(250000 - subtotal)} lagi untuk gratis ongkir.`);
    window.dispatchEvent(new Event("cartUpdated"));
  }
  async function mutate(path, method, body) {
    try { await apiFetch(path, { method, body }); await load(); return true; }
    catch (error) { toast(errorText(error, "Perubahan gagal disimpan. Coba lagi."), { kind: "error" }); await load(); return false; }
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
    } catch (error) { message(error.message || "Pembayaran gagal", true); return; }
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

  // Kept until the server answers: if a request times out after the order was
  // made, the next click replays that order instead of failing on an empty cart.
  let checkoutKey = null;

  document.addEventListener("DOMContentLoaded", () => {
    load(); document.getElementById("clearCartBtn")?.addEventListener("click", () => mutate("/cart", "DELETE"));
    document.getElementById("checkoutForm")?.addEventListener("submit", async event => {
      event.preventDefault(); const button = event.currentTarget.querySelector('[type="submit"]'); if (button.disabled) return; button.disabled = true;
      checkoutKey = checkoutKey || idempotencyKey();
      try {
        const result = await apiFetch("/cart/checkout", { method: "POST", idempotencyKey: checkoutKey, body: { shipping_address: document.getElementById("shippingAddress").value.trim(), payment_method: document.getElementById("paymentMethod").value } });
        checkoutKey = null; await load();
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
      } catch (error) { if (error.status >= 400 && error.status < 500) checkoutKey = null; message(errorText(error, "Checkout gagal"), true); }
      finally { button.disabled = false; }
    });
  });
})();
