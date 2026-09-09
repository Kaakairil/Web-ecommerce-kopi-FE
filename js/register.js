// Register Page Scripts - register.html
// Handler untuk form pendaftaran dan interaksi halaman register

document.addEventListener("DOMContentLoaded", function () {
	const registerForm = document.getElementById("komaRegisterForm");

	if (registerForm) {
		registerForm.addEventListener("submit", function (e) {
			e.preventDefault();
			handleRegistrationSuccess();
		});
	}
});

function handleRegistrationSuccess() {
	const btn = document.querySelector(
		'#komaRegisterForm button[type="submit"]',
	);
	if (!btn) return;

	btn.disabled = true;
	btn.innerHTML =
		'<span class="material-symbols-outlined animate-spin text-[16px]">progress_activity</span><span>Menyiapkan Akun Anda...</span>';

	setTimeout(function () {
		btn.classList.remove("bg-roast-caramel");
		btn.classList.add("bg-processing-leaf");
		btn.innerHTML =
			'<span class="material-symbols-outlined text-[16px]">check_circle</span><span>Selamat Datang di KoMa!</span>';

		setTimeout(function () {
			window.location.href = "login.html";
		}, 1200);
	}, 1200);
}
