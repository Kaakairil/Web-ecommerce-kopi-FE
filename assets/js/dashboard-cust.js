document.addEventListener("DOMContentLoaded", async () => {
  try {
    const { data } = await apiFetch("/customer/dashboard"), money = value => `Rp ${Number(value || 0).toLocaleString("id-ID")}`;
    document.getElementById("stat-total-orders").textContent = data.total_orders;
    document.getElementById("stat-total-spent").textContent = money(data.total_spent);
    const body = document.getElementById("recent-orders-body"); body.replaceChildren();
    (data.recent_transactions || []).forEach(order => { const row = document.createElement("tr");
      [order.transaction_code, "—", new Date(order.created_at).toLocaleDateString("id-ID"), money(order.total_amount), order.status].forEach(value => { const cell = document.createElement("td"); cell.className = "py-3 px-3"; cell.textContent = value || "—"; row.append(cell); }); body.append(row);
    });
  } catch (error) { const body = document.getElementById("recent-orders-body"); if (body) body.textContent = error.message || "Data dashboard gagal dimuat"; }
});
