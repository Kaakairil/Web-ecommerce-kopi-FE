// api.js — single API client for KoMa FE.
// apiFetch(path, {method, body, idempotencyKey, auth}) -> {status, message, data}
// Throws {status, message} on error. 401 clears the session and redirects.
// Circuit breaker: 5 consecutive failures opens for 30s. GETs retry twice
// (300ms then 900ms). 10s timeout via AbortController.
(function () {
	"use strict";

	var BASE = String(
		(typeof window !== "undefined" && window.API_BASE) || "http://127.0.0.1:5000/api"
	).replace(/\/$/, "") + "/v1";

	var BREAK_THRESHOLD = 5;
	var OPEN_MS = 30000;
	var RETRY_DELAYS = [300, 900];
	var TIMEOUT_MS = 10000;

	var breaker = { failures: 0, openedAt: 0 };

	function breakerOpen() {
		return breaker.failures >= BREAK_THRESHOLD &&
			Date.now() - breaker.openedAt < OPEN_MS;
	}

	function recordSuccess() {
		breaker.failures = 0;
	}

	function recordFailure() {
		if (breaker.failures === 0) breaker.openedAt = Date.now();
		breaker.failures += 1;
	}

	function delay(ms) {
		return new Promise(function (res) { setTimeout(res, ms); });
	}

	var loginPath = typeof location !== "undefined" &&
		(/(^|\/)login\.html$/.test(location.pathname) ||
			location.pathname.endsWith("/pages/login.html"));

	function clearSession() {
		try {
			localStorage.removeItem("accessToken");
			localStorage.removeItem("refreshToken");
			localStorage.removeItem("currentUser");
		} catch (e) { /* storage unavailable */ }
	}

	function clearSessionAndRedirect() {
		clearSession();
		// No redirect from the login page itself — a failed login must stay
		// on the form so "Invalid credentials" is visible (H2 regression).
		if (!loginPath) {
			window.location.href = "../pages/login.html";
		}
	}

	var renewal = null;
	/** Requests that expire together share one renewal: the token works only once. */
	function tryRefresh() {
		if (!renewal) {
			renewal = renewSession();
			renewal.then(function () { renewal = null; });
		}
		return renewal;
	}

	/**
	 * Try to mint a new access token with the stored refresh token.
	 * Returns true when the session was refreshed; false otherwise (and
	 * clears the session when refresh is impossible/expired).
	 */
	function renewSession() {
		var refresh = null;
		try { refresh = localStorage.getItem("refreshToken"); } catch (e) { /* node */ }
		if (!refresh) { clearSession(); return Promise.resolve(false); }
		return fetch(BASE + "/refresh", {
			method: "POST",
			headers: { "Content-Type": "application/json" },
			body: JSON.stringify({ refresh_token: refresh }),
		}).then(function (resp) {
			if (!resp.ok) { clearSession(); return false; }
			return resp.json().catch(function () { return {}; }).then(function (payload) {
				var data = payload && payload.data;
				if (!data || !data.access_token) { clearSession(); return false; }
				try {
					localStorage.setItem("accessToken", data.access_token);
					if (data.refresh_token) localStorage.setItem("refreshToken", data.refresh_token);
				} catch (e) { /* storage unavailable */ }
				return true;
			});
		}).catch(function () { clearSession(); return false; });
	}

	/**
	 * @param {string} path e.g. "/products" — no /api/v1 prefix
	 * @param {{method?:string, body?:object, idempotencyKey?:string, auth?:boolean}} opts
	 * @returns {Promise<{status:string,message:string,data:any}>}
	 */
	function apiFetch(path, opts) {
		opts = opts || {};
		if (breakerOpen()) {
			return Promise.reject({ status: 503, message: "Server unreachable, coba lagi nanti" });
		}

		var method = (opts.method || "GET").toUpperCase();
		var headers = { "Content-Type": "application/json" };
		if (opts.idempotencyKey) headers["Idempotency-Key"] = opts.idempotencyKey;
		if (opts.auth !== false) {
			var token = null;
			try { token = localStorage.getItem("accessToken"); } catch (e) { /* node */ }
			if (token) headers["Authorization"] = "Bearer " + token;
		}

		var attempt = function (tryIndex) {
			var controller = new AbortController();
			var timer = setTimeout(function () { controller.abort(); }, TIMEOUT_MS);
			return fetch(BASE + path, {
				method: method,
				headers: headers,
				body: opts.body !== undefined ? JSON.stringify(opts.body) : undefined,
				signal: controller.signal,
			}).then(function (resp) {
				clearTimeout(timer);
				// With auth:false a 401 is the answer itself (wrong password),
				// not an expired session: fall through and report it.
				if (resp.status === 401 && opts.auth !== false) {
					// One refresh attempt before giving up: the 15-min access
					// token must not log the user out while a 30-day refresh
					// token is still valid. `refreshed` guards against loops.
					if (opts.refreshed) {
						clearSessionAndRedirect();
						throw { status: 401, message: "Sesi berakhir, silakan login" };
					}
					return tryRefresh().then(function (ok) {
						if (!ok) {
							clearSessionAndRedirect();
							throw { status: 401, message: "Sesi berakhir, silakan login" };
						}
						var retry = Object.assign({}, opts, { refreshed: true });
						return apiFetch(path, retry);
					});
				}
				return resp.json().catch(function () { return {}; }).then(function (payload) {
					if (!resp.ok) {
						throw {
							status: resp.status,
							message: (payload && payload.message) || ("HTTP " + resp.status),
							data: payload && payload.data,
						};
					}
					recordSuccess();
					return payload;
				});
			}).catch(function (err) {
				clearTimeout(timer);
				// Already a thrown API error object — pass through (no retry
				// for HTTP-level errors; only network failures retry).
				if (err && typeof err.status === "number") {
					recordFailure();
					throw err;
				}
				// Network/timeout failure: retry GETs with backoff
				var isNetwork = err instanceof TypeError || err.name === "AbortError";
				if (isNetwork && method === "GET" && tryIndex < RETRY_DELAYS.length) {
					return delay(RETRY_DELAYS[tryIndex]).then(function () {
						return attempt(tryIndex + 1);
					});
				}
				recordFailure();
				throw { status: 0, message: "Tidak dapat terhubung ke server" };
			});
		};

		return attempt(0);
	}

	// --- self-check: open index.html#selftest, or `node js/api.js` ---------
	function selfCheck() {
		return new Promise(function (resolve) {
			var failures = 0;
			function assert(name, cond) {
				if (cond) { console.log("PASS", name); }
				else { failures += 1; console.error("FAIL", name); }
			}

			// 1. fake fetch: 2 network failures then success (exercises retry)
			// Shared by the redirect checks in tests 5/6: `location` can only
			// be defined once (non-configurable), so both stages must read the
			// same binding.
			var redirected = false;
			try {
				Object.defineProperty(window, "location", {
					value: {
						get href() { return ""; },
						set href(v) { redirected = true; },
					},
				});
			} catch (e) { /* non-browser */ }

			var calls = 0;
			var realFetch = typeof fetch !== "undefined" ? fetch : null;
			window.fetch = function () {
				calls += 1;
				if (calls <= 2) return Promise.reject(new TypeError("network down"));
				return Promise.resolve({
					ok: true, status: 200,
					json: function () { return Promise.resolve({ status: "success", message: "ok", data: [1, 2] }); },
				});
			};

			var promise = apiFetch("/products").then(function (result) {
				assert("GET retries then succeeds", result.data.length === 2 && calls === 3);

				// 2. HTTP error passes through as thrown {status, message}
				window.fetch = function () {
					return Promise.resolve({
						ok: false, status: 409,
						json: function () { return Promise.resolve({ status: "error", message: "out of stock", data: { error: "INSUFFICIENT_STOCK" } }); },
					});
				};
				return apiFetch("/cart/checkout", { method: "POST", body: {}, idempotencyKey: "k" });
			}).catch(function (err) {
				assert("HTTP error throws {status, message}", err.status === 409 && err.message === "out of stock");
			}).then(function () {
				// 3. breaker opens after threshold of consecutive failures
				recordSuccess();
				window.fetch = function () {
					return Promise.reject(new TypeError("still down"));
				};
				// one failed GET (retries exhausted → network-failure path)
				return apiFetch("/products").catch(function (err) {
					assert("network failure throws status 0", err.status === 0);
				});
			}).then(function () {
				// 4. breaker open: reject fast without calling fetch
				var attemptsAfterThreshold = 0;
				while (!breakerOpen() && attemptsAfterThreshold < 10) {
					recordFailure();
					attemptsAfterThreshold += 1;
				}
				calls = 0;
				window.fetch = function () { calls += 1; throw new TypeError("should not be called"); };
				return apiFetch("/products").catch(function (err) {
					assert("breaker open rejects fast", breakerOpen() && err.status === 503 && calls === 0);
					window.fetch = realFetch;
					recordSuccess();
					assert("recordSuccess resets breaker", !breakerOpen());
				});
			}).then(function () {
				// 5. H2: 401 with a valid refresh token → refresh + retry, no redirect
				try { localStorage.setItem("refreshToken", "rt-valid"); } catch (e) {}
				var calls401 = 0;
				window.fetch = function (url, init) {
					calls401 += 1;
					if (String(url).indexOf("/refresh") !== -1) {
						return Promise.resolve({
							ok: true, status: 200,
							json: function () { return Promise.resolve({ status: "success", data: { access_token: "new-access", refresh_token: "rt-new" } }); },
						});
					}
					if (calls401 <= 2) {
						return Promise.resolve({ ok: false, status: 401, json: function () { return Promise.resolve({}); } });
					}
					return Promise.resolve({
						ok: true, status: 200,
						json: function () { return Promise.resolve({ status: "success", message: "ok", data: [1] }); },
					});
				};
				var realHrefSetter = window.location;
				return apiFetch("/products").then(function (result) {
					assert("401 refreshes then retries", result.data.length === 1 && localStorage.getItem("accessToken") === "new-access");
					assert("no redirect after successful refresh", !redirected);
				});
			}).then(function () {
				// 6. H2: 401 with no refresh token → session cleared, redirect
				try { localStorage.removeItem("refreshToken"); } catch (e) {}
				window.fetch = function () {
					return Promise.resolve({ ok: false, status: 401, json: function () { return Promise.resolve({}); } });
				};
				return apiFetch("/products").catch(function (err) {
					assert("401 without refresh redirects", err.status === 401 && redirected);
					assert("session cleared", !localStorage.getItem("accessToken"));
				});
			}).then(function () {
				// 7. H2: refresh attempt fails → no infinite loop, one retry max
				try { localStorage.setItem("refreshToken", "rt-bad"); } catch (e) {}
				var callCount = 0;
				window.fetch = function (url) {
					callCount += 1;
					if (String(url).indexOf("/refresh") !== -1) {
						return Promise.resolve({ ok: false, status: 401, json: function () { return Promise.resolve({}); } });
					}
					return Promise.resolve({ ok: false, status: 401, json: function () { return Promise.resolve({}); } });
				};
				return apiFetch("/products").catch(function (err) {
					assert("failed refresh ends in 401 throw", err.status === 401);
					assert("no refresh loop (≤3 calls: req+refresh+retry)", callCount <= 3);
					window.fetch = realFetch;
					recordSuccess();
					console.log(failures === 0 ? "SELF-CHECK: ALL PASS" : "SELF-CHECK: " + failures + " FAILURES");
					resolve(failures);
				});
			});
		});
	}

	if (typeof window !== "undefined" && window.location && window.location.hash === "#selftest") {
		window.addEventListener("DOMContentLoaded", function () { selfCheck(); });
	}

	if (typeof window !== "undefined") {
		window.apiFetch = apiFetch;
		window.apiSelfCheck = selfCheck;
	}

	if (typeof module !== "undefined" && module.exports) {
		module.exports = { apiFetch: apiFetch, selfCheck: selfCheck };
		if (require.main === module) {
			// node shim so the IIFE body above can reference window;
			// localStorage stub so the refresh-flow self-checks (5-7) run in node
			global.window = global;
			if (typeof localStorage === "undefined") {
				var store = {};
				global.localStorage = {
					getItem: function (k) { return Object.prototype.hasOwnProperty.call(store, k) ? store[k] : null; },
					setItem: function (k, v) { store[k] = String(v); },
					removeItem: function (k) { delete store[k]; },
				};
			}
			selfCheck().then(function (failures) {
				process.exit(failures === 0 ? 0 : 1);
			});
		}
	}
})();
