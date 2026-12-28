// Run: node --test tests/api.test.js
const test = require("node:test");
const assert = require("node:assert/strict");

test("a rejected login reports the server's reason and keeps the session untouched", async () => {
  const store = { accessToken: "a", refreshToken: "r" };
  global.window = global;
  global.localStorage = { getItem: (k) => store[k] ?? null, setItem: (k, v) => { store[k] = v; }, removeItem: (k) => { delete store[k]; } };
  const calls = [];
  global.fetch = async (url) => { calls.push(url); return { ok: false, status: 401, json: async () => ({ message: "Invalid credentials" }) }; };
  const { apiFetch } = require("../assets/js/api.js");
  await assert.rejects(apiFetch("/login", { method: "POST", auth: false, body: {} }), (e) => e.status === 401 && e.message === "Invalid credentials");
  assert.equal(calls.length, 1);
  assert.equal(store.refreshToken, "r");
});
