// Run: node --test tests/ui.test.js
const test = require("node:test");
const assert = require("node:assert/strict");
const { priceInfo, roastOf, matchesRoast, apiBaseFor, orderStatus, errorText, orderActions } = require("../assets/js/ui.js");

test("shown price is the price the backend charges, never discounted twice", () => {
  const info = priceInfo({ price: 70000, original_price: 80000, discount_percentage: 18.75 });
  assert.equal(info.price, 70000);
  assert.equal(info.original, 80000);
  assert.equal(info.percent, 13); // real saving, not the stale stored percentage
});

test("no discount is claimed when the original price is missing or lower", () => {
  assert.deepEqual(priceInfo({ price: 120000, original_price: 115000 }), { price: 120000, original: null, percent: 0 });
  assert.deepEqual(priceInfo({ price: 98000, original_price: null }), { price: 98000, original: null, percent: 0 });
});

test("roast levels normalise case and mixed values", () => {
  assert.equal(roastOf({ roast_level: "Light-Medium" }), "light");
  assert.equal(roastOf({ roast_level: "Dark" }), "dark");
  assert.equal(roastOf({ roast_level: null }), "green");
  assert.ok(matchesRoast({ roast_level: "medium" }, "all"));
  assert.ok(!matchesRoast({ roast_level: "medium" }, "dark"));
});

test("Vercel hosts use the same-origin proxy, others the Railway API", () => {
  assert.equal(apiBaseFor("koma-coffee.vercel.app"), "/api");
  assert.match(apiBaseFor("komaproduction.up.railway.app"), /^https:\/\/komaproduction-be/);
  assert.match(apiBaseFor("vercel.app.evil.test"), /^https:\/\/komaproduction-be/);
});

test("every order status the backend sets has an Indonesian label", () => {
  for (const [status, label] of [["pending", "Menunggu"], ["paid", "Dibayar"], ["shipped", "Dikirim"], ["completed", "Selesai"], ["cancelled", "Dibatalkan"], ["expired", "Kedaluwarsa"]]) {
    assert.equal(orderStatus(status).label, label);
  }
  assert.equal(orderStatus("aneh").label, "aneh");
});

test("admin only sees order steps the backend accepts", () => {
  const steps = (status, payment_method) => orderActions({ status, payment_method }).map((step) => step.to);
  assert.deepEqual(steps("pending", "Bank Transfer"), ["paid", "cancelled"]);
  assert.deepEqual(steps("pending", "Cash on Delivery"), ["shipped", "cancelled"]);
  assert.deepEqual(steps("paid", "QRIS"), ["shipped"]); // cancelling needs a refund
  assert.deepEqual(steps("shipped", "QRIS"), ["completed"]);
  for (const status of ["completed", "cancelled", "expired"]) assert.deepEqual(steps(status), []);
});

test("checkout errors tell the buyer what to change, not a raw code", () => {
  assert.equal(errorText({ status: 409, message: "Checkout failed: INSUFFICIENT_STOCK", data: { error: "INSUFFICIENT_STOCK", product: "Toraja", available: 3 } }), "Stok Toraja tinggal 3. Kurangi jumlahnya lalu coba lagi.");
  assert.equal(errorText({ data: { error: "INSUFFICIENT_STOCK", product: "Toraja", available: 0 } }), "Stok Toraja habis. Hapus dari keranjang untuk melanjutkan.");
  assert.equal(errorText({ data: { error: "EMPTY_CART" } }), "Keranjang masih kosong.");
});

test("known backend messages are translated, unknown ones pass through", () => {
  assert.equal(errorText({ message: "Email already registered" }), "Email ini sudah terdaftar. Masuk atau pakai email lain.");
  assert.equal(errorText({ status: 429, message: "Too many requests" }), "Terlalu banyak percobaan. Tunggu sebentar lalu coba lagi.");
  assert.equal(errorText({ message: "Sesuatu" }, "Gagal"), "Sesuatu");
  assert.equal(errorText({}, "Gagal"), "Gagal");
});
