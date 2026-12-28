// ui.js: shared storefront UI. Prices, product cards, product dialog, toast,
// fly-to-cart. Loaded on every page before the page script.
(function (root) {
	"use strict";

	const rupiah = (value) => `Rp ${Number(value || 0).toLocaleString("id-ID")}`;

	/** `price` is what the backend charges; `original_price` is only the strike-through. */
	function priceInfo(product) {
		const price = Number(product.price || 0);
		const original = Number(product.original_price || 0);
		if (original <= price) return { price, original: null, percent: 0 };
		return { price, original, percent: Math.round((1 - price / original) * 100) };
	}

	/** light | medium | dark | green (unroasted). "Light-Medium" counts as light. */
	function roastOf(product) {
		const level = String(product.roast_level || "").toLowerCase();
		return ["light", "medium", "dark"].find((name) => level.startsWith(name)) || "green";
	}

	const matchesRoast = (product, roast) => !roast || roast === "all" || roastOf(product) === roast;

	const ORDER_STATUS = {
		pending: ["Menunggu", "bg-roast-amber/15 text-roast-deep"],
		paid: ["Dibayar", "bg-primary/15 text-primary"],
		shipped: ["Dikirim", "bg-secondary/15 text-on-secondary-container"],
		completed: ["Selesai", "bg-processing-leaf/15 text-tertiary"],
		cancelled: ["Dibatalkan", "bg-error/15 text-error"],
		expired: ["Kedaluwarsa", "bg-error/15 text-error"],
	};
	function orderStatus(status) {
		const [label, tone] = ORDER_STATUS[status] || [status || "-", "bg-surface-container-high text-on-surface-variant"];
		return { label, tone };
	}

	const STEP = {
		paid: { to: "paid", label: "Tandai dibayar", ask: "Pastikan uangnya sudah masuk ke rekening. Langkah ini tidak bisa dibatalkan.", done: "ditandai sudah dibayar" },
		shipped: { to: "shipped", label: "Kirim", ask: "Tandai setelah paket diserahkan ke kurir. Langkah ini tidak bisa dibatalkan.", done: "ditandai dikirim" },
		completed: { to: "completed", label: "Selesaikan", ask: "Tandai setelah pembeli menerima paketnya. Langkah ini tidak bisa dibatalkan.", done: "selesai" },
		cancelled: { to: "cancelled", label: "Batalkan", danger: true, ask: "Stok pesanan ini kembali ke toko. Pesanan yang batal tidak bisa dibuka lagi.", done: "dibatalkan, stoknya sudah kembali" },
	};
	/** Next steps an admin may take. Mirrors the rules of POST /payments/advance. */
	function orderActions(order) {
		switch (order.status) {
			case "pending": return [order.payment_method === "Cash on Delivery" ? STEP.shipped : STEP.paid, STEP.cancelled];
			case "paid": return [STEP.shipped];
			case "shipped": return [STEP.completed];
			default: return [];
		}
	}

	const API_TEXT = {
		"Order was changed meanwhile": "Status pesanan ini baru saja berubah. Data terbaru sudah dimuat.",
		"Stock was changed meanwhile": "Stok baru saja berubah, mungkin karena ada pesanan. Periksa angka terbaru lalu simpan lagi.",
		"Email already registered": "Email ini sudah terdaftar. Masuk atau pakai email lain.",
		"Username already taken": "Nama pengguna ini sudah dipakai. Coba nama lain.",
		"Email already registered or username taken": "Email atau nama pengguna ini sudah dipakai.",
		"Invalid email address": "Alamat email tidak valid.",
		"Password must be at least 8 characters": "Kata sandi minimal 8 karakter.",
		"Too many requests": "Terlalu banyak percobaan. Tunggu sebentar lalu coba lagi.",
		"Checkout failed": "Pesanan gagal dibuat. Coba lagi.",
	};
	/** Turn an apiFetch error into a sentence the buyer can act on. */
	function errorText(error, fallback) {
		const { message, data } = error || {};
		const product = (data && data.product) || "salah satu produk";
		switch (data && data.error) {
			case "INSUFFICIENT_STOCK":
				return data.available > 0
					? `Stok ${product} tinggal ${data.available}. Kurangi jumlahnya lalu coba lagi.`
					: `Stok ${product} habis. Hapus dari keranjang untuk melanjutkan.`;
			case "PRODUCT_UNAVAILABLE": return `${product[0].toUpperCase()}${product.slice(1)} sudah tidak dijual. Hapus dari keranjang untuk melanjutkan.`;
			case "EMPTY_CART": return "Keranjang masih kosong.";
		}
		return API_TEXT[message] || message || fallback;
	}

	if (typeof module !== "undefined" && module.exports) {
		module.exports = { orderActions, orderStatus, errorText, rupiah, priceInfo, roastOf, matchesRoast, apiBaseFor: require("./config.js").apiBaseFor };
		return;
	}

	const ROAST_LABEL = { light: "Light roast", medium: "Medium roast", dark: "Dark roast", green: "Green beans" };
	const EASE_OUT = "cubic-bezier(0.23, 1, 0.32, 1)";
	const EASE_IN_OUT = "cubic-bezier(0.77, 0, 0.175, 1)";
	const reducedMotion = () => root.matchMedia("(prefers-reduced-motion: reduce)").matches;
	// ui.js always sits at <root>/assets/js/, so page links resolve from anywhere.
	const SCRIPT_SRC = document.currentScript.src;
	const pageUrl = (name) => new URL(`../../pages/${name}`, SCRIPT_SRC).href;

	function el(tag, className, text) {
		const node = document.createElement(tag);
		if (className) node.className = className;
		if (text !== undefined) node.textContent = text;
		return node;
	}

	function icon(name, className) {
		const node = el("span", `material-symbols-outlined ${className || ""}`, name);
		node.setAttribute("aria-hidden", "true");
		return node;
	}

	/** Run a DOM update as a view transition where supported, else directly. */
	function morph(update) {
		if (!document.startViewTransition || reducedMotion() || document.hidden) { update(); return Promise.resolve(); }
		const transition = document.startViewTransition(update);
		transition.ready.catch(() => {}); // skipped by a newer one: the update still ran
		return transition.finished.catch(() => {});
	}

	/** Table row; a cell is text, a DOM node, or { status } for a status pill. */
	function orderRow(cells) {
		const row = el("tr");
		cells.forEach((value) => {
			const cell = el("td", "py-3 px-3 text-xs");
			if (value instanceof Node) cell.append(value);
			else if (value && typeof value === "object") {
				const { label, tone } = orderStatus(value.status);
				cell.append(el("span", `inline-block px-2 py-0.5 rounded-full text-xs font-bold ${tone}`, label));
			} else cell.textContent = value || "-";
			row.append(cell);
		});
		return row;
	}

	function messageRow(text, columns = 5) {
		const row = el("tr"), cell = el("td", "py-6 px-3 text-on-surface-variant", text);
		cell.colSpan = columns;
		row.append(cell);
		return row;
	}

	// --- Toast -----------------------------------------------------------
	let toastTimer;
	function toast(message, options) {
		const { kind = "success", action } = options || {};
		let node = document.getElementById("koma-toast");
		if (!node) {
			node = el("div", "koma-toast");
			node.id = "koma-toast";
			node.setAttribute("role", "status");
			document.body.append(node);
			node.getBoundingClientRect(); // commit the hidden state so the first show animates
		}
		// A modal <dialog> sits in the top layer and would cover the toast.
		const host = document.querySelector("dialog[open]") || document.body;
		if (node.parentNode !== host) { host.append(node); node.getBoundingClientRect(); }
		node.replaceChildren(icon(kind === "error" ? "error" : "check_circle"), el("span", "koma-toast__text", message));
		if (action) {
			const link = el("a", "koma-toast__action", action.label);
			link.href = action.href;
			node.append(link);
		}
		node.dataset.kind = kind;
		node.dataset.open = "";
		clearTimeout(toastTimer);
		toastTimer = setTimeout(() => { delete node.dataset.open; }, action ? 6000 : 3200);
	}

	// --- Cart feedback ---------------------------------------------------
	function bumpCart() {
		const badge = document.getElementById("cartCount");
		if (!badge || reducedMotion()) return;
		badge.animate([{ transform: "scale(1)" }, { transform: "scale(1.45)" }, { transform: "scale(1)" }], { duration: 320, easing: EASE_OUT });
	}

	/** Send a copy of the product photo to the cart button. */
	function flyToCart(image) {
		const target = document.getElementById("cartCount");
		if (!image || !target || reducedMotion()) return Promise.resolve();
		const from = image.getBoundingClientRect();
		const to = target.getBoundingClientRect();
		if (!from.width || !to.width) return Promise.resolve();
		const size = Math.min(from.width, from.height, 180);
		const ghost = image.cloneNode();
		ghost.removeAttribute("id");
		ghost.alt = "";
		ghost.style.viewTransitionName = "none"; // the clone must not share the dialog photo's name
		ghost.className = "koma-ghost";
		const left = from.left + (from.width - size) / 2;
		const top = from.top + (from.height - size) / 2;
		Object.assign(ghost.style, { width: `${size}px`, height: `${size}px`, left: `${left}px`, top: `${top}px` });
		(document.querySelector("dialog[open]") || document.body).append(ghost);
		const dx = to.left + to.width / 2 - (left + size / 2);
		const dy = to.top + to.height / 2 - (top + size / 2);
		return ghost.animate([
			{ transform: "translate(0, 0) scale(1)", opacity: 1 },
			{ transform: `translate(${dx * 0.45}px, ${dy * 0.45 - 60}px) scale(0.6)`, opacity: 1, offset: 0.5 },
			{ transform: `translate(${dx}px, ${dy}px) scale(0.1)`, opacity: 0.5 },
		], { duration: 620, easing: EASE_IN_OUT }).finished.catch(() => {}).then(() => ghost.remove());
	}

	/** Add to the server cart. Guests are invited to log in, not thrown out of the page. */
	async function addToCart(product, options) {
		const { button, image, quantity = 1 } = options || {};
		if (!root.authApi.user()) {
			toast("Masuk dulu untuk menyimpan ke keranjang.", { action: { label: "Masuk", href: pageUrl("login.html") } });
			return false;
		}
		if (button) { button.disabled = true; button.dataset.state = "busy"; }
		try {
			await root.apiFetch("/cart/add", { method: "POST", body: { product_id: Number(product.id), quantity } });
			toast(`${product.name} masuk keranjang.`, { action: { label: "Lihat", href: pageUrl("cart.html") } });
			flyToCart(image).then(async () => { await root.updateCartCount?.(); bumpCart(); });
			if (button) {
				button.dataset.state = "done";
				setTimeout(() => { delete button.dataset.state; }, 1400);
			}
			return true;
		} catch (error) {
			toast(error.message || "Produk gagal ditambahkan. Coba lagi.", { kind: "error" });
			if (button) delete button.dataset.state;
			return false;
		} finally {
			if (button) button.disabled = false;
		}
	}

	function addButton(product, getImage, getQuantity) {
		const inStock = Number(product.stock || 0) > 0;
		const button = el("button", "koma-add");
		button.type = "button";
		button.disabled = !inStock;
		const face = (name, label) => { const part = el("span", `koma-add__${name}`); part.append(icon(name === "done" ? "check" : "add_shopping_cart"), document.createTextNode(label)); return part; };
		if (inStock) {
			const done = face("done", "Masuk");
			done.setAttribute("aria-hidden", "true");
			button.append(face("idle", "Tambah"), done);
			button.setAttribute("aria-label", `Tambah ${product.name} ke keranjang`);
			button.addEventListener("click", () => addToCart(product, { button, image: getImage(), quantity: getQuantity ? getQuantity() : 1 }));
		} else {
			button.textContent = "Stok habis";
		}
		return button;
	}

	function photo(product, className) {
		const img = el("img", className);
		img.alt = product.name || "Produk";
		img.loading = "lazy";
		img.decoding = "async";
		img.addEventListener("error", () => { const box = el("div", `${className} koma-noimage`); box.append(icon("coffee")); img.replaceWith(box); }, { once: true });
		img.src = product.image_url || "";
		return img;
	}

	function priceBlock(product) {
		const info = priceInfo(product);
		const wrap = el("p", "koma-price");
		wrap.append(el("strong", "", rupiah(info.price)));
		if (info.original) {
			const old = el("s", "", rupiah(info.original));
			old.setAttribute("aria-label", `Harga awal ${rupiah(info.original)}`);
			wrap.append(old);
		}
		return wrap;
	}

	// --- Product card ----------------------------------------------------
	function productCard(product, index) {
		const card = el("article", "koma-card");
		card.dataset.productId = product.id;
		card.style.setProperty("--i", Math.min(index || 0, 5));
		const media = el("div", "koma-card__media");
		const img = photo(product, "koma-card__img");
		media.append(img);
		const { percent } = priceInfo(product);
		if (percent > 0) media.append(el("span", "koma-card__deal", `Hemat ${percent}%`));
		const body = el("div", "koma-card__body");
		const heading = el("h3");
		const open = el("button", "koma-card__open", product.name || "Produk"); // ::after covers the card
		open.type = "button";
		open.setAttribute("aria-haspopup", "dialog");
		open.addEventListener("click", () => openProduct(product, card));
		heading.append(open);
		const foot = el("div", "koma-card__foot");
		foot.append(priceBlock(product), addButton(product, () => media.querySelector("img")));
		body.append(heading, el("p", "koma-card__meta", [ROAST_LABEL[roastOf(product)], product.origin].filter(Boolean).join(", ")));
		if (product.flavor_notes) body.append(el("p", "koma-card__notes", product.flavor_notes));
		body.append(foot);
		card.append(media, body);
		return card;
	}

	// --- Product dialog --------------------------------------------------
	function buildDialog(product) {
		const dialog = el("dialog", "koma-dialog");
		dialog.setAttribute("aria-labelledby", "koma-dialog-title");
		const media = el("div", "koma-dialog__media");
		media.append(photo(product, "koma-dialog__img"));
		const body = el("div", "koma-dialog__body");
		const title = el("h2", "", product.name || "Produk");
		title.id = "koma-dialog-title";
		body.append(title, priceBlock(product));
		if (product.description) body.append(el("p", "koma-dialog__text", product.description));
		const facts = el("dl", "koma-facts");
		[["Rasa", product.flavor_notes], ["Asal", product.origin], ["Sangrai", ROAST_LABEL[roastOf(product)]], ["Proses", product.process], ["Seduhan", product.brewing_methods], ["Stok", Number(product.stock || 0) > 0 ? `${product.stock} tersedia` : "Habis"]]
			.filter(([, value]) => value)
			.forEach(([name, value]) => { const row = el("div"); row.append(el("dt", "", name), el("dd", "", value)); facts.append(row); });
		body.append(facts);
		const buy = el("div", "koma-dialog__buy");
		let quantity = 1;
		if (Number(product.stock || 0) > 0) buy.append(stepper(quantity, Number(product.stock), (next) => { quantity = next; }, product.name));
		buy.append(addButton(product, () => media.querySelector("img"), () => quantity));
		body.append(buy);
		const close = el("button", "koma-dialog__close");
		close.type = "button";
		close.setAttribute("aria-label", "Tutup detail produk");
		close.append(icon("close"));
		close.autofocus = true;
		const scroller = el("div", "koma-dialog__scroll");
		scroller.append(media, body);
		dialog.append(close, scroller);
		return { dialog, close };
	}

	/** Open the detail view; the card photo grows into the dialog photo. */
	function openProduct(product, card) {
		if (document.querySelector("dialog.koma-dialog")) return;
		const { dialog, close } = buildDialog(product);
		const cardImg = card.querySelector(".koma-card__img");
		const dialogImg = dialog.querySelector(".koma-dialog__img");
		const share = (node) => { if (node) node.style.viewTransitionName = "product-photo"; };
		const unshare = (node) => { if (node) node.style.viewTransitionName = ""; };
		share(cardImg);
		const opened = morph(() => { unshare(cardImg); share(dialogImg); document.body.append(dialog); dialog.showModal(); });
		let closing = false;
		const dismiss = async () => {
			if (closing) return;
			closing = true;
			await opened;
			const toastNode = dialog.querySelector("#koma-toast");
			await morph(() => {
				if (toastNode) document.body.append(toastNode);
				dialog.close();
				dialog.remove();
				if (cardImg.isConnected) share(cardImg);
			});
			unshare(cardImg);
			card.querySelector(".koma-card__open")?.focus({ preventScroll: true });
		};
		close.addEventListener("click", dismiss);
		dialog.addEventListener("cancel", (event) => { event.preventDefault(); dismiss(); });
		dialog.addEventListener("click", (event) => { if (event.target === dialog) dismiss(); });
	}

	// --- Quantity stepper --------------------------------------------------
	function stepper(value, max, onChange, name) {
		let current = value;
		const wrap = el("div", "koma-stepper");
		wrap.setAttribute("role", "group");
		wrap.setAttribute("aria-label", `Jumlah ${name || "produk"}`);
		const minus = el("button"), plus = el("button"), out = el("output", "", String(current));
		minus.type = plus.type = "button";
		minus.append(icon("remove")); plus.append(icon("add"));
		minus.setAttribute("aria-label", "Kurangi"); plus.setAttribute("aria-label", "Tambah");
		const sync = () => { out.textContent = String(current); minus.disabled = current <= 1; plus.disabled = current >= max; };
		const step = (delta) => { const next = Math.min(max, Math.max(1, current + delta)); if (next !== current) { current = next; sync(); onChange(current); } };
		minus.addEventListener("click", () => step(-1));
		plus.addEventListener("click", () => step(1));
		sync();
		wrap.append(minus, out, plus);
		return wrap;
	}

	/** Reveal `.koma-reveal` blocks once. Without JS or IO they are simply visible. */
	function watchReveals() {
		const nodes = document.querySelectorAll(".koma-reveal");
		if (!nodes.length || !("IntersectionObserver" in root) || reducedMotion()) return;
		const observer = new IntersectionObserver((entries) => entries.forEach((entry) => {
			if (!entry.isIntersecting) return;
			entry.target.classList.remove("is-waiting");
			observer.unobserve(entry.target);
		}), { rootMargin: "0px 0px -12% 0px" });
		nodes.forEach((node) => {
			if (node.getBoundingClientRect().top < root.innerHeight) return;
			node.classList.add("is-waiting");
			observer.observe(node);
		});
	}

	function wireMenu() {
		const button = document.getElementById("menu-btn"), panel = document.getElementById("mobile-nav");
		if (!button || !panel) return;
		button.addEventListener("click", () => button.setAttribute("aria-expanded", String(!panel.classList.contains("hidden"))));
	}

	document.addEventListener("DOMContentLoaded", () => { watchReveals(); wireMenu(); });

	root.formatRupiah = rupiah;
	root.komaUI = { orderActions, orderStatus, errorText, orderRow, messageRow, rupiah, priceInfo, roastOf, matchesRoast, ROAST_LABEL, el, icon, morph, toast, addToCart, productCard, stepper, photo, pageUrl, reducedMotion };
})(typeof window !== "undefined" ? window : globalThis);
