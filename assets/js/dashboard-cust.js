document.addEventListener("DOMContentLoaded", async () => {
  const { rupiah, orderRow, messageRow, errorText } = window.komaUI;
  const body = document.getElementById("recent-orders-body");
  const set = (id, value) => { const node = document.getElementById(id); if (node) node.textContent = value; };
  try {
    const { data } = await apiFetch("/customer/dashboard");
    const orders = data.recent_transactions || [];
    set("stat-total-orders", data.total_orders);
    set("stat-total-spent", rupiah(data.total_spent));
    set("stat-cart-items", data.cart?.item_count ?? 0);
    set("stat-success-orders", data.successful_orders ?? orders.filter((order) => ["paid", "shipped", "completed"].includes(order.status)).length);
    body.replaceChildren(...(orders.length
      ? orders.map((order) => orderRow([order.transaction_code, order.items_summary, new Date(order.created_at).toLocaleDateString("id-ID"), rupiah(order.total_amount), { status: order.status }]))
      : [messageRow("Belum ada pesanan.")]));
  } catch (error) {
    if (error.status === 403) { location.replace("dashboard-admin.html"); return; }
    body.replaceChildren(messageRow(errorText(error, "Data dashboard gagal dimuat")));
  }
});
