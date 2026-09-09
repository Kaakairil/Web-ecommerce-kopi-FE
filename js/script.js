const API_URL = window.API_BASE || "http://127.0.0.1:5000/api";

function formatRupiah(value) {
	return `Rp ${Number(value || 0).toLocaleString("id-ID")}`;
}

function getCart() {
	try {
		return JSON.parse(localStorage.getItem("cart") || "[]");
	} catch {
		return [];
	}
}

function setCart(cart) {
	localStorage.setItem("cart", JSON.stringify(cart));
	window.dispatchEvent(new Event("cartUpdated"));
}

function updateCartCount() {
	const count = getCart().reduce(
		(sum, item) => sum + Number(item.quantity || 1),
		0,
	);
	document.querySelectorAll("#cartCount").forEach((el) => {
		el.textContent = count;
	});
}

function productImage(product) {
	return product.image_url || product.image || "img/story.jpg";
}

function productMeta(product) {
	const text =
		`${product.name || ""} ${product.description || ""}`.toLowerCase();
	if (text.includes("gayo"))
		return {
			origin: "Aceh Gayo",
			roast: "Light-Medium",
			process: "Natural",
			notes: ["Black Tea", "Honey", "Brown Sugar"],
			meter: 55,
		};
	if (text.includes("toraja"))
		return {
			origin: "Toraja Sapan",
			roast: "Medium",
			process: "Washed",
			notes: ["Tamarind", "Herbal", "Dark Cocoa"],
			meter: 65,
		};
	if (text.includes("bali") || text.includes("kintamani"))
		return {
			origin: "Bali Kintamani",
			roast: "Light",
			process: "Honey",
			notes: ["Citrus", "Jasmine", "Caramel"],
			meter: 38,
		};
	if (text.includes("flores") || text.includes("bajawa"))
		return {
			origin: "Flores Bajawa",
			roast: "Medium-Dark",
			process: "Washed",
			notes: ["Macadamia", "Vanilla", "Chocolate"],
			meter: 78,
		};
	return {
		origin: product.origin || "Nusantara",
		roast: product.roast || "Medium",
		process: product.process || "Fresh Roast",
		notes: ["Caramel", "Nutty", "Clean Cup"],
		meter: 62,
	};
}

function syncAuthLink() {
	const authBtn = document.getElementById("authBtn");
	if (!authBtn) return;
	let user = null;
	try {
		user = JSON.parse(localStorage.getItem("currentUser") || "null");
	} catch {}
	if (!user) return;
	authBtn.textContent = user.username || "Akun";
	authBtn.href = user.is_admin
		? "dashboard_admin.html"
		: "dashboard_cust.html";
}

window.formatRupiah = formatRupiah;
window.getCart = getCart;
window.setCart = setCart;
window.updateCartCount = updateCartCount;
window.productImage = productImage;
window.productMeta = productMeta;

document.addEventListener("DOMContentLoaded", () => {
	updateCartCount();
	syncAuthLink();
	window.addEventListener("storage", updateCartCount);
	window.addEventListener("cartUpdated", updateCartCount);
});
