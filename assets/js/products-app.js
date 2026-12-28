// Catalogue: search, roast chips, sort and stock filter over the live list.
(function () {
	"use strict";
	const { productCard, matchesRoast, morph, toast } = window.komaUI;
	const byId = (id) => document.getElementById(id);
	const cards = new Map(); // reuse nodes so photos never reload while filtering
	let products = [], roast = "all", filterRun = 0;

	const debounce = (fn, wait = 200) => { let timer; return (...args) => { clearTimeout(timer); timer = setTimeout(() => fn(...args), wait); }; };
	const SORTS = {
		"price-low": (a, b) => a.price - b.price,
		"price-high": (a, b) => b.price - a.price,
		"name-asc": (a, b) => a.name.localeCompare(b.name),
		"name-desc": (a, b) => b.name.localeCompare(a.name),
	};

	function visibleProducts() {
		const query = byId("searchInput").value.toLowerCase().trim();
		const list = products.filter((p) => matchesRoast(p, roast)
			&& (byId("stockFilter").value === "all" || Number(p.stock || 0) > 0)
			&& (!query || [p.name, p.description, p.origin, p.flavor_notes].filter(Boolean).join(" ").toLowerCase().includes(query)));
		const sort = SORTS[byId("sortSelect").value];
		return sort ? list.sort(sort) : list;
	}

	function cardFor(product, index) {
		if (!cards.has(product.id)) cards.set(product.id, productCard(product, index));
		return cards.get(product.id);
	}

	// Cards carry a transition name only while filtering; otherwise they would
	// paint above the product dialog during its own transition.
	const nameCards = (on) => cards.forEach((card, id) => { card.style.viewTransitionName = on ? `product-${id}` : ""; });

	function render(first) {
		const list = visibleProducts();
		const update = () => {
			byId("productsGrid").replaceChildren(...list.map(cardFor));
			byId("productsGrid").classList.toggle("is-entering", first === true);
			byId("resultCount").textContent = list.length;
			byId("emptyState").classList.toggle("hidden", list.length > 0);
			document.querySelectorAll("[data-roast-chip]").forEach((chip) => chip.setAttribute("aria-pressed", String(chip.dataset.roastChip === roast)));
		};
		// Typing stays instant; only deliberate filter changes slide cards around.
		if (first !== false) { update(); return; }
		nameCards(true);
		const run = ++filterRun;
		morph(() => { update(); nameCards(true); }).then(() => { if (run === filterRun) nameCards(false); });
	}

	function reset() {
		byId("searchInput").value = ""; byId("sortSelect").value = "default"; byId("stockFilter").value = "all"; roast = "all";
		render(false);
	}

	document.addEventListener("DOMContentLoaded", async () => {
		const wanted = new URLSearchParams(location.search).get("roast");
		if (["light", "medium", "dark", "green"].includes(wanted)) roast = wanted;
		byId("searchInput").addEventListener("input", debounce(() => render()));
		["sortSelect", "stockFilter"].forEach((id) => byId(id).addEventListener("change", () => render(false)));
		document.querySelectorAll("[data-roast-chip]").forEach((chip) => chip.addEventListener("click", () => { roast = chip.dataset.roastChip; render(false); }));
		["resetFiltersBtn", "resetEmptyBtn"].forEach((id) => byId(id).addEventListener("click", reset));
		try {
			products = (await apiFetch("/products", { auth: false })).data || [];
			render(true);
			const chip = document.querySelector(`[data-roast-chip="${roast}"]`);
			chip.parentElement.scrollLeft = chip.offsetLeft - chip.parentElement.offsetLeft - 16;
		} catch (error) {
			byId("productsGrid").textContent = "Produk belum dapat dimuat. Muat ulang halaman untuk mencoba lagi.";
			toast(error.message || "Produk gagal dimuat", { kind: "error" });
		}
	});
})();
