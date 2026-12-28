(function () {
	"use strict";
	const store = (key, value) => { try { value == null ? localStorage.removeItem(key) : localStorage.setItem(key, typeof value === "string" ? value : JSON.stringify(value)); } catch (_) {} };
	const user = () => { try { return JSON.parse(localStorage.getItem("currentUser") || "null"); } catch (_) { return null; } };
	const saveSession = (token, refresh, profile) => { store("accessToken", token); store("refreshToken", refresh); store("currentUser", profile); };
	const clear = () => ["accessToken", "refreshToken", "currentUser"].forEach((key) => store(key, null));
	const api = { user, isAdmin: () => !!(user() && user().is_admin), saveSession, clear,
		async login(identifier, password) { const result = await apiFetch("/login", { method: "POST", auth: false, body: identifier.includes("@") ? { email: identifier, password } : { username: identifier, password } }); saveSession(result.data.access_token, result.data.refresh_token, result.data.user); return result.data.user; },
		async register(profile) { return apiFetch("/register", { method: "POST", auth: false, body: profile }); },
		async logout() { let refresh = null; try { refresh = localStorage.getItem("refreshToken"); } catch (_) {} try { await apiFetch("/logout", { method: "POST", body: { refresh_token: refresh } }); } finally { clear(); } }
	};
	window.authApi = api;
	window.updateCartCount = async function () {
		const badge = document.getElementById("cartCount");
		if (!badge || !api.user()) { if (badge) badge.textContent = "0"; return; }
		try { const result = await apiFetch("/cart"); badge.textContent = (result.data.items || []).reduce((sum, item) => sum + Number(item.quantity || 0), 0); }
		catch (_) { badge.textContent = "-"; } // unknown is not zero
	};
	document.addEventListener("DOMContentLoaded", () => {
		const badge = document.getElementById("cartCount");
		if (badge && api.user()) badge.textContent = "…"; // unknown until the cart arrives
		// The cart page loads the cart itself and sets the badge from it.
		if (!document.getElementById("cartItemsList")) window.updateCartCount();
		const account = document.getElementById("account-btn");
		if (account && api.user()) account.onclick = () => { location.href = api.isAdmin() ? "../pages/dashboard-admin.html" : "../pages/dashboard-cust.html"; };
		const login = document.getElementById("komaLoginForm");
		login?.addEventListener("submit", async (event) => { event.preventDefault(); const btn = login.querySelector('[type="submit"]'); if (btn) btn.disabled = true; try { const profile = await api.login(document.getElementById("identifier").value.trim(), document.getElementById("password").value); location.href = profile.is_admin ? "../pages/dashboard-admin.html" : "../pages/dashboard-cust.html"; } catch (error) { komaUI.toast(error.status === 401 ? "Email atau kata sandi salah." : komaUI.errorText(error, "Gagal masuk. Coba lagi."), { kind: "error" }); if (btn) btn.disabled = false; } });
		const register = document.getElementById("komaRegisterForm");
		register?.addEventListener("submit", async (event) => { event.preventDefault(); const password = document.getElementById("reg-password").value; if (password !== document.getElementById("reg-confirm").value) return komaUI.toast("Kata sandi tidak sama.", { kind: "error" }); const btn = register.querySelector('[type="submit"]'); if (btn) btn.disabled = true; try { await api.register({ username: document.getElementById("reg-fullname").value.trim(), email: document.getElementById("reg-email").value.trim(), phone: document.getElementById("reg-phone").value.trim(), password }); location.href = "../pages/login.html"; } catch (error) { komaUI.toast(komaUI.errorText(error, "Pendaftaran gagal. Coba lagi."), { kind: "error" }); if (btn) btn.disabled = false; } });
		document.querySelectorAll("[data-logout]").forEach((button) => button.addEventListener("click", async () => { await api.logout().catch(() => {}); location.href = "../index.html"; }));
	});
})();
