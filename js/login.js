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

	// Toggle password visibility
	const togglePasswordBtn = document.getElementById("togglePasswordBtn");
	if (togglePasswordBtn) {
		togglePasswordBtn.addEventListener("click", function () {
			const passwordField = document.getElementById("password");
			const eyeIcon = document.getElementById("pwdEyeIcon");

			if (passwordField.type === "password") {
				passwordField.type = "text";
				eyeIcon.textContent = "visibility_off";
			} else {
				passwordField.type = "password";
				eyeIcon.textContent = "visibility";
			}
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
