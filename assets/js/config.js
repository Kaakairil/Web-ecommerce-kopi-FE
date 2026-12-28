// API origin. The Railway API only answers its own CORS allowlist, so Vercel
// hosts go through the same-origin /api rewrite in vercel.json instead.
// Local dev sets window.API_BASE before this script loads.
(function (root) {
	"use strict";
	function apiBaseFor(hostname) {
		return /\.vercel\.app$/.test(hostname)
			? "/api"
			: "https://komaproduction-be.up.railway.app/api";
	}
	if (typeof module !== "undefined" && module.exports) { module.exports = { apiBaseFor }; return; }
	root.API_BASE = root.API_BASE || apiBaseFor(root.location.hostname);
})(typeof window !== "undefined" ? window : globalThis);
