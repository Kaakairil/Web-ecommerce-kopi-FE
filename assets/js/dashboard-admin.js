document.addEventListener("DOMContentLoaded", async () => {
  try {
    const [{ data: stats }, { data: orders }] = await Promise.all([apiFetch("/admin/dashboard"), apiFetch("/admin/transactions?per_page=100")]);
    const money = value => `Rp ${Number(value || 0).toLocaleString("id-ID")}`;
    document.getElementById("stat-revenue").textContent = money(stats.total_revenue);
    document.getElementById("stat-pending-orders").textContent = orders.filter(order => order.status === "pending").length;
    const body = document.getElementById("admin-orders-body"); body.replaceChildren();
    orders.slice(0, 15).forEach(order => { const row = document.createElement("tr");
      [order.transaction_code, order.username, money(order.total_amount), order.status].forEach(value => { const cell = document.createElement("td"); cell.className = "py-3 px-3"; cell.textContent = value || "—"; row.append(cell); }); body.append(row);
    });
  } catch (error) { const body = document.getElementById("admin-orders-body"); if (body) body.textContent = error.message || "Data dashboard gagal dimuat"; }
});
