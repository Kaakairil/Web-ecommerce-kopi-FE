document.addEventListener("DOMContentLoaded", async () => {
  try {
    const [{ data: stats }, { data: orders }] = await Promise.all([apiFetch("/admin/dashboard"), apiFetch("/admin/transactions?per_page=100")]);
    const money = value => `Rp ${Number(value || 0).toLocaleString("id-ID")}`;
    const set = (id, value) => { const el = document.getElementById(id); if (el) el.textContent = value; };
    set("stat-revenue", money(stats.total_revenue));
    set("stat-total-users", stats.total_users);
    set("stat-low-stock", stats.low_stock_products);
    set("stat-pending-orders", orders.filter(order => order.status === "pending").length);
    const pill = status => { const map = { pending: ["bg-roast-amber/15", "text-roast-amber"], processing: ["bg-primary/15", "text-primary"], shipped: ["bg-secondary/15", "text-secondary"], completed: ["bg-processing-leaf/15", "text-processing-leaf"], cancelled: ["bg-error/15", "text-error"] }; const [bg, text] = map[status] || ["bg-surface-container-high", "text-on-surface-variant"]; return `<span class="px-2 py-0.5 rounded-full text-[10px] font-bold ${bg} ${text}">${status}</span>`; };
    const body = document.getElementById("admin-orders-body"); body.replaceChildren();
    orders.slice(0, 15).forEach(order => { const row = document.createElement("tr");
      const cells = [[order.transaction_code, "text"], [order.username, "text"], [money(order.total_amount), "text"], [order.status, "pill"]];
      cells.forEach(([value, kind]) => { const cell = document.createElement("td"); cell.className = "py-3 px-3 text-xs"; if (kind === "pill") cell.innerHTML = pill(value || "pending"); else cell.textContent = value || "—"; row.append(cell); }); body.append(row);
    });
  } catch (error) { const body = document.getElementById("admin-orders-body"); if (body) body.textContent = error.message || "Data dashboard gagal dimuat"; }
});
