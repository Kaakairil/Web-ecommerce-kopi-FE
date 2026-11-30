// Login Page Scripts - login.html
// Handler untuk form login dan interaksi halaman login

document.addEventListener("DOMContentLoaded", function () {
	const loginForm = document.getElementById("komaLoginForm");

	if (loginForm) {
		loginForm.addEventListener("submit", function (e) {
			e.preventDefault();
			handleLoginSubmit();
		});
	}

	// Member benefit cards — rendered from data instead of duplicated markup
	const MEMBER_BENEFITS = [
		{
			icon: "percent",
			iconClasses: "bg-roast-amber/30 text-golden-honey",
			title: "Diskon 10% Batch Sangrai",
			description: "Alokasi istimewa setiap jadwal sangrai awal bulan.",
		},
		{
			icon: "tune",
			iconClasses: "bg-processing-leaf/30 text-tertiary-fixed",
			title: "Free Grind Customization",
			description: "Pilihan gilingan presisi dari Whole Bean hingga Espresso.",
		},
		{
			icon: "table_bar",
			iconClasses: "bg-golden-honey/30 text-golden-honey",
			title: "Akses Tasting Table",
			description: "Sesi cupping privat bulanan bersama Q-Grader KoMa.",
		},
	];

	const benefitsList = document.getElementById("memberBenefitsList");
	if (benefitsList) {
		benefitsList.innerHTML = MEMBER_BENEFITS.map(function (b) {
			return (
				'<div class="flex items-start gap-3 p-3 rounded-xl bg-surface-container-lowest/10 hover:bg-surface-container-lowest/15 transition-all">' +
				'<div class="p-2 rounded-lg flex items-center justify-center shrink-0 ' +
				b.iconClasses +
				'">' +
				'<span class="material-symbols-outlined text-[20px]">' +
				b.icon +
				"</span></div>" +
				"<div>" +
				'<h3 class="text-sm font-semibold text-surface-container-lowest">' +
				b.title +
				"</h3>" +
				'<p class="text-[11px] text-latte-crema/75">' +
				b.description +
				"</p></div></div>"
			);
		}).join("");
	}

	// Toggle password visibility
	const togglePasswordBtn = document.getElementById("togglePasswordBtn");
	const passwordField = document.getElementById("password");
	const eyeIcon = document.getElementById("pwdEyeIcon");

	if (togglePasswordBtn && passwordField && eyeIcon) {
		togglePasswordBtn.addEventListener("click", function () {
			const show = passwordField.type === "password";
			passwordField.type = show ? "text" : "password";
			eyeIcon.textContent = show ? "visibility_off" : "visibility";
			togglePasswordBtn.setAttribute("aria-pressed", String(show));
			togglePasswordBtn.setAttribute(
				"aria-label",
				show ? "Sembunyikan kata sandi" : "Tampilkan kata sandi"
			);
		});
	}
});

function handleLoginSubmit() {
	const btn = document.querySelector('#komaLoginForm button[type="submit"]');
	const label = document.getElementById("btnLabel");

	if (!btn || !label) return;

	btn.disabled = true;
	label.textContent = "Menyiapkan Racikan...";

	setTimeout(function () {
		if (typeof handleLoginSubmit === "function") {
			handleLoginSubmit();
		} else {
			label.textContent = "Berhasil Masuk!";
			setTimeout(function () {
				btn.disabled = false;
				label.textContent = "Masuk ke Akun KoMa";
			}, 1500);
		}
	}, 800);
}
