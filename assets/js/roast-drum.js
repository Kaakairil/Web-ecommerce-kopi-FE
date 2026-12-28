// roast-drum.js: beans tumbling in a drum; their colour follows the roast dial.
// createRoastDrum(canvas) -> { setRoast(0..1) }. Stops when offscreen or hidden.
(function () {
	"use strict";
	const STOPS = [[196, 146, 88], [132, 78, 40], [48, 28, 19]]; // light, medium, dark
	const COUNT = 74, SIZE = 400, RADIUS = 184;

	function roastColor(t, shade) {
		const x = Math.min(0.9999, Math.max(0, t)) * 2, i = Math.floor(x), f = x - i;
		return STOPS[i].map((c, k) => Math.round(Math.min(255, (c + (STOPS[i + 1][k] - c) * f) * shade)));
	}

	window.createRoastDrum = function (canvas) {
		const ctx = canvas.getContext("2d");
		const still = window.matchMedia("(prefers-reduced-motion: reduce)");
		const beans = Array.from({ length: COUNT }, (_, i) => {
			const a = i * 2.4, d = Math.sqrt(i / COUNT) * RADIUS * 0.8;
			return { x: Math.cos(a) * d, y: Math.sin(a) * d, vx: 0, vy: 0, r: 15 + (i * 7 % 5), spin: a, turn: 0, shade: 0.86 + (i * 13 % 10) / 32 };
		});
		let roast = 0.5, shown = 0.5, boost = 0, frame = 0, visible = false;

		function step() {
			const speed = 1.5 + boost;
			boost *= 0.96;
			for (const b of beans) { b.vy += 0.2; b.vx *= 0.99; b.vy *= 0.99; b.x += b.vx; b.y += b.vy; b.spin += b.turn; b.turn *= 0.97; }
			for (let pass = 0; pass < 2; pass += 1) {
				for (let i = 0; i < COUNT; i += 1) for (let j = i + 1; j < COUNT; j += 1) {
					const a = beans[i], b = beans[j], dx = b.x - a.x, dy = b.y - a.y, min = (a.r + b.r) * 0.86, d2 = dx * dx + dy * dy;
					if (d2 >= min * min || d2 === 0) continue;
					const d = Math.sqrt(d2), nx = dx / d, ny = dy / d, push = (min - d) / 2;
					a.x -= nx * push; a.y -= ny * push; b.x += nx * push; b.y += ny * push;
					const rel = (b.vx - a.vx) * nx + (b.vy - a.vy) * ny;
					if (rel < 0) { const k = rel * 0.55; a.vx += nx * k; a.vy += ny * k; b.vx -= nx * k; b.vy -= ny * k; }
				}
				for (const b of beans) {
					const d = Math.hypot(b.x, b.y), limit = RADIUS - b.r * 0.8;
					if (d <= limit) continue;
					const nx = b.x / d, ny = b.y / d;
					b.x = nx * limit; b.y = ny * limit;
					const out = b.vx * nx + b.vy * ny;
					if (out > 0) { b.vx -= out * nx * 1.2; b.vy -= out * ny * 1.2; }
					// the turning wall drags beans along with it
					b.vx += (-ny * speed * 2.2 - b.vx) * 0.12; b.vy += (nx * speed * 2.2 - b.vy) * 0.12;
					b.turn = 0.02 * speed;
				}
			}
			shown += (roast - shown) * 0.09;
		}

		function draw() {
			const scale = canvas.width / SIZE;
			ctx.setTransform(scale, 0, 0, scale, canvas.width / 2, canvas.height / 2);
			ctx.clearRect(-SIZE / 2, -SIZE / 2, SIZE, SIZE);
			for (const b of beans) {
				const [r, g, bl] = roastColor(shown, b.shade);
				ctx.save();
				ctx.translate(b.x, b.y);
				ctx.rotate(b.spin);
				ctx.fillStyle = `rgb(${r},${g},${bl})`;
				ctx.beginPath(); ctx.ellipse(0, 0, b.r * 1.22, b.r * 0.86, 0, 0, Math.PI * 2); ctx.fill();
				ctx.fillStyle = "rgba(255,240,222,0.16)";
				ctx.beginPath(); ctx.ellipse(-b.r * 0.2, -b.r * 0.38, b.r * 0.72, b.r * 0.24, -0.12, 0, Math.PI * 2); ctx.fill();
				ctx.strokeStyle = `rgb(${r * 0.5 | 0},${g * 0.46 | 0},${bl * 0.42 | 0})`;
				ctx.lineWidth = 2.2; ctx.lineCap = "round";
				ctx.beginPath(); ctx.moveTo(-b.r * 1.08, 0); ctx.bezierCurveTo(-b.r * 0.4, b.r * 0.34, b.r * 0.4, -b.r * 0.34, b.r * 1.08, 0); ctx.stroke();
				ctx.restore();
			}
		}

		// Fixed 60 Hz simulation so 120/144 Hz screens do not spin the drum faster.
		let last = 0, owed = 0;
		function loop(now) {
			owed = Math.min(owed + (now - (last || now)), 50);
			last = now;
			while (owed >= 16) { step(); owed -= 16; }
			draw();
			frame = requestAnimationFrame(loop);
		}
		function sync() {
			const run = visible && !document.hidden && !still.matches;
			if (run && !frame) { last = 0; owed = 0; frame = requestAnimationFrame(loop); }
			if (!run && frame) { cancelAnimationFrame(frame); frame = 0; }
		}
		function resize() {
			const px = Math.round(canvas.clientWidth * Math.min(window.devicePixelRatio || 1, 2));
			if (px && canvas.width !== px) { canvas.width = canvas.height = px; draw(); }
		}

		for (let i = 0; i < 160; i += 1) step(); // settle before first paint
		new ResizeObserver(resize).observe(canvas);
		new IntersectionObserver(([entry]) => { visible = entry.isIntersecting; sync(); }).observe(canvas);
		document.addEventListener("visibilitychange", sync);
		still.addEventListener("change", sync);
		resize(); draw();

		return {
			setRoast(value) {
				boost = Math.min(3, boost + Math.abs(value - roast) * 5);
				roast = value;
				if (still.matches) { shown = value; draw(); }
			},
		};
	};
})();
