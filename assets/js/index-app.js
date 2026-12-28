// Homepage: featured products and the roast dial.
(function () {
	"use strict";
	const { productCard, roastOf, priceInfo, rupiah, photo, el, pageUrl } = window.komaUI;

	const ROASTS = {
		light: { name: "Light roast", text: "Asam buah yang segar, aroma bunga, dan body ringan seperti teh. Paling terasa di V60 atau Kalita." },
		medium: { name: "Medium roast", text: "Manis karamel dan kacang panggang yang seimbang. Enak untuk Aeropress maupun French press." },
		dark: { name: "Dark roast", text: "Cokelat pahit, rempah hangat, body tebal. Pas untuk espresso dan kopi susu." },
	};
	const levelFor = (value) => (value < 34 ? "light" : value < 67 ? "medium" : "dark");
	const available = (product) => Number(product.stock || 0) > 0;

	function renderFeatured(products) {
		const mount = document.getElementById("productsPreview");
		if (!mount) return;
		const picks = products.filter(available).sort((a, b) => Number(b.is_featured) - Number(a.is_featured) || Number(roastOf(a) === "green") - Number(roastOf(b) === "green"));
		if (!picks.length) { mount.textContent = "Belum ada produk yang tersedia saat ini."; return; }
		mount.replaceChildren(...picks.slice(0, 3).map(productCard));
	}

	function setupDial() {
		const input = document.getElementById("roastRange");
		if (!input) return { setProducts() {} };
		const canvas = document.getElementById("roastDrum");
		const drum = canvas && window.createRoastDrum ? window.createRoastDrum(canvas) : null;
		const title = document.getElementById("roastName"), text = document.getElementById("roastText"), list = document.getElementById("roastMatches"), link = document.getElementById("roastLink");
		let products = null, level = null;

		function renderMatches() {
			if (!products) return;
			const matches = products.filter((product) => available(product) && roastOf(product) === level).slice(0, 3);
			if (!matches.length) { list.replaceChildren(el("li", "roast__none", "Belum ada stok untuk tingkat ini.")); return; }
			list.replaceChildren(...matches.map((product) => {
				const item = el("li"), row = el("a", "roast__match");
				row.href = `${pageUrl("products.html")}?roast=${level}`;
				const label = el("span", "roast__match-name", product.name);
				row.append(photo(product, "roast__match-img"), label, el("span", "roast__match-price", rupiah(priceInfo(product).price)));
				item.append(row);
				return item;
			}));
		}

		function update() {
			const value = Number(input.value), next = levelFor(value);
			drum?.setRoast(value / 100);
			input.setAttribute("aria-valuetext", ROASTS[next].name);
			if (next === level) return;
			level = next;
			title.textContent = ROASTS[level].name;
			text.textContent = ROASTS[level].text;
			link.href = `${pageUrl("products.html")}?roast=${level}`;
			link.textContent = `Lihat semua ${ROASTS[level].name.toLowerCase()}`;
			document.querySelectorAll("[data-roast]").forEach((button) => button.setAttribute("aria-pressed", String(button.dataset.roast === level)));
			renderMatches();
		}

		input.addEventListener("input", update);
		document.querySelectorAll("[data-roast]").forEach((button) => button.addEventListener("click", () => {
			input.value = { light: 8, medium: 50, dark: 94 }[button.dataset.roast];
			update();
		}));
		update();
		return { setProducts(next) { products = next; renderMatches(); } };
	}

	document.addEventListener("DOMContentLoaded", async () => {
		const dial = setupDial();
		try {
			const { data = [] } = await apiFetch("/products", { auth: false });
			renderFeatured(data);
			dial.setProducts(data);
		} catch (error) {
			const mount = document.getElementById("productsPreview");
			if (mount) mount.textContent = "Produk belum dapat dimuat. Muat ulang halaman untuk mencoba lagi.";
			document.getElementById("roastMatches")?.replaceChildren();
		}
	});
})();
