document.addEventListener("DOMContentLoaded", async () => {
  try {
    const { data } = await apiFetch("/customer/dashboard"), money = value => `Rp ${Number(value || 0).toLocaleString("id-ID")}`;
    const set = (id, value) => { const el = document.getElementById(id); if (el) el.textContent = value; };
    set("stat-total-orders", data.total_orders);
    set("stat-total-spent", money(data.total_spent));
    set("stat-cart-items", (data.cart?.items || []).reduce((sum, item) => sum + Number(item.quantity || 0), 0));
    set("stat-success-orders", (data.recent_transactions || []).filter(order => order.status !== "pending" && order.status !== "cancelled").length);
    const pill = status => { const map = { pending: ["bg-roast-amber/15", "text-roast-amber"], processing: ["bg-primary/15", "text-primary"], shipped: ["bg-secondary/15", "text-secondary"], completed: ["bg-processing-leaf/15", "text-processing-leaf"], cancelled: ["bg-error/15", "text-error"] }; const [bg, text] = map[status] || ["bg-surface-container-high", "text-on-surface-variant"]; return `<span class="px-2 py-0.5 rounded-full text-[10px] font-bold ${bg} ${text}">${status}</span>`; };
    const body = document.getElementById("recent-orders-body"); body.replaceChildren();
    (data.recent_transactions || []).forEach(order => { const row = document.createElement("tr");
      const cells = [[order.transaction_code, "text"], [order.items_summary || "—", "text"], [new Date(order.created_at).toLocaleDateString("id-ID"), "text"], [money(order.total_amount), "text"], [order.status, "pill"]];
      cells.forEach(([value, kind]) => { const cell = document.createElement("td"); cell.className = "py-3 px-3 text-xs"; if (kind === "pill") cell.innerHTML = pill(value || "pending"); else cell.textContent = value || "—"; row.append(cell); }); body.append(row);
    });
  } catch (error) { const body = document.getElementById("recent-orders-body"); if (body) body.textContent = error.message || "Data dashboard gagal dimuat"; }
});
