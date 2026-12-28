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

test("requests that expire together share one renewal and stay signed in", async () => {
  const store = { accessToken: "old", refreshToken: "r1" };
  global.window = global;
  global.localStorage = { getItem: (k) => store[k] ?? null, setItem: (k, v) => { store[k] = v; }, removeItem: (k) => { delete store[k]; } };
  let valid = "r1", renewals = 0;
  const reply = (status, data) => ({ ok: status === 200, status, json: async () => ({ data }) });
  global.fetch = async (url, init) => {
    await new Promise((done) => setTimeout(done, 5));
    if (!url.endsWith("/refresh")) return init.headers.Authorization === `Bearer new${renewals}` ? reply(200, url) : reply(401);
    // Like the backend: each renewal token works once.
    if (JSON.parse(init.body).refresh_token !== valid) return reply(401);
    renewals += 1; valid = `r${renewals + 1}`;
    return reply(200, { access_token: `new${renewals}`, refresh_token: valid });
  };
  const { apiFetch } = require("../assets/js/api.js");
  const load = () => Promise.all(["/a", "/b", "/c"].map((path) => apiFetch(path)));
  assert.equal((await load()).length, 3);
  assert.equal(renewals, 1);
  store.accessToken = "old again"; // and the next expiry renews once more
  assert.equal((await load()).length, 3);
  assert.equal(renewals, 2);
  assert.equal(store.refreshToken, "r3");
});
