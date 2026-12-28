document.addEventListener("DOMContentLoaded", async () => {
  const { rupiah, orderRow, messageRow, errorText } = window.komaUI;
  const body = document.getElementById("admin-orders-body");
  const set = (id, value) => { const node = document.getElementById(id); if (node) node.textContent = value; };
  try {
    const [{ data: stats }, { data: orders }] = await Promise.all([apiFetch("/admin/dashboard"), apiFetch("/admin/transactions?per_page=15")]);
    set("stat-revenue", rupiah(stats.total_revenue));
    set("stat-total-users", stats.total_users);
    set("stat-low-stock", stats.low_stock_products);
    set("stat-pending-orders", stats.pending_transactions ?? orders.filter((order) => order.status === "pending").length);
    body.replaceChildren(...(orders.length
      ? orders.map((order) => orderRow([order.transaction_code, order.username, order.items_summary, rupiah(order.total_amount), { status: order.status }]))
      : [messageRow("Belum ada pesanan.")]));
  } catch (error) {
    if (error.status === 403) { location.replace("dashboard-cust.html"); return; }
    body.replaceChildren(messageRow(errorText(error, "Data dashboard gagal dimuat")));
  }
});
