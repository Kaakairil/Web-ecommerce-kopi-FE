// Admin dashboard: figures, order steps (paid, shipped, done, cancel) and stock.
document.addEventListener("DOMContentLoaded", () => {
  const { rupiah, orderRow, messageRow, errorText, orderActions, toast, el } = window.komaUI;
  const PAGE = 15, MAX_ORDERS = 100; // 100 is the most the backend returns at once
  const byId = (id) => document.getElementById(id);
  const ordersBody = byId("admin-orders-body"), stockBody = byId("admin-stock-body");
  const stockRows = new Map(); // product id -> row, so a refresh keeps what is being typed
  let shown = PAGE;

  async function loadStats(fresh) {
    const { data } = await apiFetch(`/admin/dashboard${fresh ? "?fresh=1" : ""}`);
    byId("stat-revenue").textContent = rupiah(data.total_revenue);
    byId("stat-total-users").textContent = data.total_users;
    byId("stat-low-stock").textContent = data.low_stock_products;
    byId("stat-pending-orders").textContent = data.pending_transactions;
  }

  // --- Orders ------------------------------------------------------------
  async function loadOrders() {
    const { data } = await apiFetch(`/admin/transactions?per_page=${shown}`);
    ordersBody.replaceChildren(...(data.length ? data.map(orderLine) : [messageRow("Belum ada pesanan.", 6)]));
    byId("admin-more-orders").hidden = data.length < shown || shown >= MAX_ORDERS;
  }

  function orderLine(order) {
    const buyer = el("div", "admin-buyer"), actions = el("div", "admin-actions");
    buyer.append(el("strong", "", order.username), el("span", "", order.shipping_address || "Tanpa alamat"), el("span", "", order.payment_method || "-"));
    orderActions(order).forEach((step) => {
      const button = el("button", `admin-btn${step.danger ? " admin-btn--danger" : ""}`, step.label);
      button.type = "button";
      button.setAttribute("aria-label", `${step.label} ${order.transaction_code}`);
      button.addEventListener("click", () => confirmStep(order, step));
      actions.append(button);
    });
    if (!actions.children.length) actions.textContent = "-";
    return orderRow([order.transaction_code, buyer, order.items_summary, rupiah(order.total_amount), { status: order.status }, actions]);
  }

  function confirmStep(order, step) {
    const dialog = el("dialog", "koma-confirm"), buttons = el("div");
    const title = el("h2", "", `${step.label} ${order.transaction_code}?`);
    const back = el("button", "btn btn--line", "Kembali"), go = el("button", `btn ${step.danger ? "btn--danger" : "btn--main"}`, step.label);
    title.id = "koma-confirm-title"; dialog.setAttribute("aria-labelledby", title.id);
    back.type = go.type = "button";
    let busy = false;
    back.addEventListener("click", () => dialog.close());
    dialog.addEventListener("cancel", (event) => { if (busy) event.preventDefault(); });
    dialog.addEventListener("close", () => dialog.remove());
    go.addEventListener("click", async () => {
      busy = back.disabled = go.disabled = true;
      let failure = null;
      try { await apiFetch("/payments/advance", { method: "POST", body: { transaction_code: order.transaction_code, to: step.to } }); }
      catch (error) { failure = error; }
      dialog.close();
      if (failure) toast(errorText(failure, "Perubahan gagal disimpan. Coba lagi."), { kind: "error" });
      else toast(`${order.transaction_code} ${step.done}.`);
      refresh(); // after a failure too: the order may have changed elsewhere
    });
    buttons.append(back, go);
    dialog.append(title, el("p", "", step.ask), buttons);
    document.body.append(dialog);
    dialog.showModal();
  }

  // --- Stock -------------------------------------------------------------
  function stockLine(product) {
    const row = el("tr"), now = el("td", "py-3 px-3 text-sm"), cell = el("td", "py-3 px-3");
    const form = el("form", "admin-stock"), input = el("input"), save = el("button", "admin-btn", "Simpan");
    let current = null, saving = false;
    Object.assign(input, { type: "number", min: 0, max: 1000000, step: 1, required: true, inputMode: "numeric" });
    input.setAttribute("aria-label", `Stok baru ${product.name}`);
    save.setAttribute("aria-label", `Simpan stok ${product.name}`);
    const changed = () => input.value !== String(current ?? "");
    const sync = () => { save.disabled = saving || !changed(); };
    const show = (data) => {
      const typing = row.isConnected && changed();
      current = data.quantity;
      if (!typing) input.value = current ?? "";
      now.replaceChildren(current === null ? "Belum diisi" : String(current));
      if (data.low) now.append(el("span", "admin-low", current ? "Stok rendah" : "Habis"));
      sync();
    };
    input.addEventListener("input", sync);
    form.addEventListener("submit", async (event) => {
      event.preventDefault();
      if (save.disabled) return;
      saving = true; sync();
      const quantity = Number(input.value);
      try {
        await apiFetch(`/admin/stocks/${product.product_id}`, { method: "PUT", body: { quantity, expected: current } });
        current = quantity; // saved: the refresh below may now replace the input
        toast(`Stok ${product.name} sekarang ${quantity}.`);
      } catch (error) { toast(errorText(error, "Stok gagal disimpan. Coba lagi."), { kind: "error" }); }
      saving = false; sync();
      refresh();
    });
    form.append(input, save); cell.append(form);
    row.append(el("td", "py-3 px-3 text-sm font-semibold", product.name), now, cell);
    show(product);
    return { row, show, name: product.name.toLowerCase() };
  }

  async function loadStocks() {
    const { data } = await apiFetch("/admin/stocks");
    if (stockRows.size) { data.forEach((product) => stockRows.get(product.product_id)?.show(product)); return; }
    data.sort((a, b) => (a.quantity ?? -1) - (b.quantity ?? -1) || a.name.localeCompare(b.name));
    data.forEach((product) => stockRows.set(product.product_id, stockLine(product)));
    stockBody.replaceChildren(...(data.length ? [...stockRows.values()].map((item) => item.row) : [messageRow("Belum ada produk.", 3)]));
  }

  byId("stock-search").addEventListener("input", (event) => {
    const query = event.target.value.toLowerCase().trim();
    stockRows.forEach(({ row, name }) => { row.hidden = !name.includes(query); });
  });
  byId("admin-more-orders").addEventListener("click", async (event) => {
    const button = event.currentTarget;
    const before = shown;
    button.disabled = true; shown = Math.min(MAX_ORDERS, shown + PAGE);
    try { await loadOrders(); }
    catch (error) { shown = before; toast(errorText(error, "Pesanan gagal dimuat"), { kind: "error" }); }
    button.disabled = false;
  });

  // --- Loading -----------------------------------------------------------
  function refresh() {
    return Promise.all([loadStats(true), loadOrders(), loadStocks()])
      .catch((error) => toast(errorText(error, "Data terbaru gagal dimuat. Muat ulang halaman."), { kind: "error" }));
  }
  function failed(body, columns, fallback) {
    return (error) => {
      if (error.status === 403) { location.replace("dashboard-cust.html"); return; }
      body?.replaceChildren(messageRow(errorText(error, fallback), columns));
    };
  }
  loadStats().catch(failed(null));
  loadOrders().catch(failed(ordersBody, 6, "Pesanan gagal dimuat"));
  loadStocks().catch(failed(stockBody, 3, "Stok gagal dimuat"));
});
