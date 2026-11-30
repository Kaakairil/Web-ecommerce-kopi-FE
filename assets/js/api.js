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

	function clearSessionAndRedirect() {
		try {
			localStorage.removeItem("accessToken");
			localStorage.removeItem("refreshToken");
			localStorage.removeItem("currentUser");
		} catch (e) { /* storage unavailable */ }
		if (!location.pathname.endsWith("../pages/login.html")) {
			window.location.href = "../pages/login.html";
		}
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
				if (resp.status === 401) {
					clearSessionAndRedirect();
					throw { status: 401, message: "Sesi berakhir, silakan login" };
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
			// node shim so the IIFE body above can reference window
			global.window = global;
			selfCheck().then(function (failures) {
				process.exit(failures === 0 ? 0 : 1);
			});
		}
	}
})();
