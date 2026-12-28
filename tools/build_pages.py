#!/usr/bin/env python3
"""Generate all HTML pages for KoMa Coffee e-commerce matching reference design."""
import os
import re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Shared Tailwind config
TW_CONFIG = """tailwind.config = {
  darkMode: "class",
  theme: {
    extend: {
      "colors": {
        "secondary": "#855403",
        "on-error": "#ffffff",
        "processing-leaf": "#6F8352",
        "surface-variant": "#f6ded1",
        "inverse-primary": "#ffb786",
        "on-background": "#251911",
        "inverse-on-surface": "#ffede4",
        "espresso-mid": "#3D2B1F",
        "tertiary-fixed-dim": "#b8ce96",
        "roast-amber": "#B87333",
        "espresso-dark": "#2B1E16",
        "surface": "#fff8f5",
        "primary-container": "#a06235",
        "on-secondary-container": "#784a00",
        "on-primary-fixed": "#311300",
        "surface-container": "#ffeadf",
        "tertiary-container": "#647747",
        "on-surface-variant": "#52443b",
        "on-primary-fixed-variant": "#6d390f",
        "on-primary-container": "#fff5f0",
        "surface-container-lowest": "#ffffff",
        "latte-crema": "#ECE2DA",
        "secondary-container": "#ffbd6a",
        "on-secondary-fixed-variant": "#653e00",
        "primary": "#834a1f",
        "on-primary": "#ffffff",
        "primary-fixed-dim": "#ffb786",
        "roast-caramel": "#A06235",
        "error-container": "#ffdad6",
        "surface-bright": "#fff8f5",
        "tertiary-fixed": "#d4ebb1",
        "outline-variant": "#d7c2b7",
        "background": "#fff8f5",
        "on-tertiary": "#ffffff",
        "secondary-fixed-dim": "#fcba66",
        "outline": "#85746a",
        "error": "#ba1a1a",
        "primary-fixed": "#ffdcc6",
        "golden-honey": "#D99B4B",
        "golden-amber": "#B5761F",
        "surface-dim": "#edd5c8",
        "surface-container-high": "#fce3d6",
        "on-error-container": "#93000a",
        "surface-container-highest": "#f6ded1",
        "tertiary": "#4c5e31",
        "latte-light": "#F5EFEB",
        "roast-deep": "#8C4820",
        "on-tertiary-fixed-variant": "#3a4c21",
        "on-secondary": "#ffffff",
        "latte-foam": "#FDFBF7",
        "on-secondary-fixed": "#2a1700",
        "on-surface": "#251911"
      },
      "fontFamily": {
        "display-lg": ["Epilogue", "Epilogue Fallback", "sans-serif"],
        "headline-xl": ["Epilogue", "Epilogue Fallback", "sans-serif"],
        "headline-lg": ["Epilogue", "Epilogue Fallback", "sans-serif"],
        "headline-md": ["Epilogue", "Epilogue Fallback", "sans-serif"],
        "headline-sm": ["Epilogue", "Epilogue Fallback", "sans-serif"],
        "body-lg": ["Plus Jakarta Sans", "Jakarta Fallback", "sans-serif"],
        "body-md": ["Plus Jakarta Sans", "Jakarta Fallback", "sans-serif"],
        "body-sm": ["Plus Jakarta Sans", "Jakarta Fallback", "sans-serif"],
        "label-lg": ["Plus Jakarta Sans", "Jakarta Fallback", "sans-serif"],
        "label-md": ["Plus Jakarta Sans", "Jakarta Fallback", "sans-serif"],
        "label-sm": ["Plus Jakarta Sans", "Jakarta Fallback", "sans-serif"]
      },
      "spacing": {
        "max-width": "1280px",
        "space-xxs": "0.25rem",
        "space-xs": "0.5rem",
        "space-sm": "0.75rem",
        "space-md": "1rem",
        "space-lg": "1.5rem",
        "space-xl": "2rem",
        "space-2xl": "3rem",
        "space-3xl": "4rem",
        "margin-mobile": "1rem",
        "margin-tablet": "2rem",
        "margin-desktop": "3rem",
        "gutter-desktop": "1.5rem"
      }
    }
  }
};"""

def head(title):
    return f'''<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8"/><meta content="width=device-width, initial-scale=1.0" name="viewport"/><meta name="description" content="KoMa Coffee menyediakan biji kopi specialty Nusantara yang disangrai segar setiap minggu."/><link rel="icon" href="__A__assets/img/koma-logo.png" type="image/png"/><title>{title}</title><link href="https://fonts.googleapis.com" rel="preconnect"/><link crossorigin="" href="https://fonts.gstatic.com" rel="preconnect"/><link href="https://fonts.googleapis.com/css2?family=Epilogue:wght@600;700&family=Plus+Jakarta+Sans:wght@400;600;700&display=swap" rel="stylesheet"/><link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:FILL@0..1&icon_names=__ICONS__&display=block" rel="stylesheet"/><style>@layer base{{html,body{{margin:0;padding:0;}}body{{overscroll-behavior:none;}}main>:first-child{{margin-top:0!important;}}main>:last-child{{margin-bottom:0!important;}}}}html{{scrollbar-width:none;}}@supports not (scrollbar-color: auto){{::-webkit-scrollbar{{display:none;}}}}</style><script src="https://cdn.tailwindcss.com"></script><script id="tailwind-config">{TW_CONFIG}</script><link rel="stylesheet" href="__A__assets/css/koma.css"/><script>/* A skipped page transition is not an error. */for(const n of ["pageswap","pagereveal"])addEventListener(n,(e)=>{{const t=e.viewTransition;if(t)for(const p of [t.ready,t.finished,t.updateCallbackDone])p.catch(()=>{{}});}});</script></head>'''

_SKEL_ = '<div class="bg-surface-container-lowest rounded-xl overflow-hidden flex flex-col"><div class="aspect-square bg-surface-container animate-pulse"></div><div class="p-4 flex flex-col gap-2"><div class="h-3.5 bg-surface-container animate-pulse rounded w-3/4"></div><div class="h-3 bg-surface-container animate-pulse rounded w-1/2"></div><div class="h-4 bg-surface-container animate-pulse rounded w-1/3 mt-1"></div></div></div>'
SKELL_HOME = _SKEL_ * 3
SKELL_GRID = _SKEL_ * 6

NAVBAR = '''<nav class="sticky top-0 z-50 w-full bg-surface/90 backdrop-blur-xl border-b border-outline-variant/30 shadow-sm">
<div class="max-w-max-width mx-auto px-4 md:px-8 h-16 flex items-center justify-between gap-4">
<a class="flex items-center gap-2 flex-shrink-0 group" href="__P__index.html">
<img src="__P__assets/img/koma-logo.png" alt="KoMa" class="h-9 w-auto object-contain transition-transform duration-300 group-hover:scale-105" onerror="this.style.display='none';this.nextElementSibling.style.display='flex'"/>
<div class="items-center gap-1 hidden"><span class="font-bold text-lg text-primary tracking-tight">Ko</span><span class="font-bold text-lg text-espresso-dark tracking-tight">Ma</span></div>
</a>
<div class="hidden lg:flex items-center gap-1 font-semibold text-sm text-on-surface-variant">
<a class="min-h-11 px-3 py-2 rounded-lg inline-flex items-center hover:text-primary hover:bg-surface-container transition-all" href="__P__index.html">Beranda</a>
<a class="min-h-11 px-3 py-2 rounded-lg inline-flex items-center hover:text-primary hover:bg-surface-container transition-all" href="__P__products.html">Produk</a>
</div>
<div class="flex items-center gap-2 sm:gap-3">
<button class="w-11 h-11 inline-flex items-center justify-center rounded-full hover:bg-surface-container text-espresso-dark transition-colors" id="account-btn" aria-label="Akun saya" onclick="location.href='__P__login.html'">
<span class="material-symbols-outlined text-xl">person</span>
</button>
<a class="relative flex items-center gap-2 bg-surface-container-low hover:bg-surface-container px-3 py-2 rounded-full border border-outline-variant/30 text-espresso-dark transition-colors" href="__P__cart.html">
<span class="material-symbols-outlined text-xl text-primary">shopping_bag</span>
<span class="hidden sm:inline font-bold text-xs">Keranjang</span>
<span class="w-5 h-5 rounded-full bg-primary text-on-primary text-[11px] font-bold flex items-center justify-center" id="cartCount">0</span>
</a>
<button id="menu-btn" aria-label="Menu" aria-expanded="false" aria-controls="mobile-nav" class="lg:hidden w-11 h-11 inline-flex items-center justify-center rounded-xl hover:bg-surface-container text-espresso-dark" onclick="document.getElementById('mobile-nav').classList.toggle('hidden')">
<span class="material-symbols-outlined text-2xl">menu</span>
</button>
</div>
</div>
</nav>
<div class="hidden lg:hidden border-t border-outline-variant/30 bg-surface shadow-sm" id="mobile-nav">
<div class="max-w-max-width mx-auto px-4 md:px-8 py-3 flex flex-col">
<a class="min-h-11 px-4 py-2.5 rounded-lg font-semibold text-sm text-espresso-dark hover:bg-surface-container transition-colors" href="__P__index.html">Beranda</a>
<a class="min-h-11 px-4 py-2.5 rounded-lg font-semibold text-sm text-espresso-dark hover:bg-surface-container transition-colors" href="__P__products.html">Produk</a>
</div>
</div>'''

FOOTER = '''<footer class="w-full bg-espresso-dark text-surface-container-lowest mt-16">
<div class="max-w-max-width mx-auto px-4 md:px-8 pt-16 pb-8">
<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8 pb-12">
<div class="space-y-4">
<div class="flex items-center gap-2"><img src="__P__assets/img/koma-logo.png" alt="KoMa" class="h-8 w-auto brightness-0 invert object-contain" onerror="this.style.display='none'"/><span class="font-bold text-lg text-surface-container-lowest">KoMa</span></div>
<p class="text-sm text-outline-variant leading-relaxed">Biji kopi specialty Nusantara kurasi artisanal dengan transparansi rasa dari petani hingga cangkir Anda.</p>
</div>
<div class="space-y-4"><h2 class="font-bold text-golden-honey text-sm uppercase tracking-wider">Menu</h2><ul class="space-y-2 text-sm text-outline-variant"><li><a href="__P__index.html" class="hover:text-golden-honey transition-colors">Beranda</a></li><li><a href="__P__products.html" class="hover:text-golden-honey transition-colors">Produk</a></li><li><a href="__P__cart.html" class="hover:text-golden-honey transition-colors">Keranjang</a></li></ul></div>
<div class="space-y-4"><h2 class="font-bold text-golden-honey text-sm uppercase tracking-wider">Hubungi Kami</h2><ul class="space-y-2 text-sm text-outline-variant"><li>+62 812-3456-7890</li><li>info@komacoffee.com</li><li>Jakarta, Indonesia</li></ul></div>
<div class="space-y-4"><h2 class="font-bold text-golden-honey text-sm uppercase tracking-wider">Ikuti Kami</h2><div class="flex gap-2"><a href="#" class="w-11 h-11 rounded-full bg-white/10 flex items-center justify-center hover:bg-golden-honey/30 transition-colors text-sm"><span aria-hidden="true">f</span><span class="sr-only">Facebook KoMa</span></a><a href="#" class="w-11 h-11 rounded-full bg-white/10 flex items-center justify-center hover:bg-golden-honey/30 transition-colors text-sm"><span aria-hidden="true">ig</span><span class="sr-only">Instagram KoMa</span></a></div></div>
</div>
<div class="border-t border-white/10 pt-6 text-center text-xs text-outline-variant"><p>&copy; 2026 KoMa Specialty Coffee. Semua hak dilindungi.</p></div>
</div>
</footer>'''

# Icons drawn by the scripts in assets/js, on top of those found in the page.
JS_ICONS = {"add", "add_shopping_cart", "check", "check_circle", "close", "coffee", "error", "remove"}


def icon_names(content):
    """Comma-separated, sorted icon names, as the Google Fonts subset API expects."""
    found = re.findall(r'material-symbols-outlined[^>]*>([a-z0-9_]+)<', content)
    return ",".join(sorted(JS_ICONS.union(found)))


def write_file(name, content):
    content = content.replace('__ICONS__', icon_names(content))
    # __P__ prefixes page links ('' from pages/, 'pages/' from root);
    # __A__ prefixes shared assets and index.html ('../' from pages/, '' from root).
    in_pages = name.startswith('pages/')
    content = content.replace('__P__index.html', ('../' if in_pages else '') + 'index.html')
    content = content.replace('__P__assets/', '__A__assets/')
    content = content.replace('__P__', '' if in_pages else 'pages/')
    content = content.replace('__A__', '../' if in_pages else '')
    path = os.path.join(BASE, name)
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(content)
    print(f"  Written: {name} ({len(content)} bytes)")

# ============================================================
# INDEX.HTML
# ============================================================
INDEX = head("Homepage") + f'''
<body class="bg-background font-body-md text-on-surface antialiased">
{NAVBAR}
<main>
<section class="hero">
<div class="hero__copy">
<h1><span class="hero__line"><span>Eksplorasi</span></span><span class="hero__line"><span>Keaslian Rasa</span></span><span class="hero__line"><span>Kopi Nusantara</span></span></h1>
<p class="hero__sub">Biji kopi dari Gayo, Toraja, Kintamani, sampai Flores Bajawa. Disangrai setiap minggu dalam batch kecil.</p>
<div class="hero__cta">
<a href="__P__products.html" class="btn btn--main">Beli Biji Kopi Segar</a>
<a href="#sangrai" class="btn btn--line">Pilih tingkat sangrai</a>
</div>
</div>
<div class="hero__photo"><img src="__P__assets/img/petik-1600.webp" srcset="__P__assets/img/petik-800.webp 800w, __P__assets/img/petik-1600.webp 1600w" sizes="(min-width: 1024px) 75vw, 100vw" width="1600" height="1067" fetchpriority="high" alt="Tangan petani memetik ceri kopi merah yang matang"/></div>
</section>

<section class="roast koma-dark" id="sangrai">
<div class="roast__grid">
<div class="roast__drum"><canvas id="roastDrum" role="img" aria-label="Biji kopi berputar di drum sangrai, warnanya mengikuti tingkat sangrai"></canvas></div>
<div>
<h2>Geser, lihat bijinya matang.</h2>
<input id="roastRange" class="roast__range" type="range" min="0" max="100" value="50" aria-label="Tingkat sangrai"/>
<div class="roast__stops"><button type="button" data-roast="light" aria-pressed="false">Light</button><button type="button" data-roast="medium" aria-pressed="true">Medium</button><button type="button" data-roast="dark" aria-pressed="false">Dark</button></div>
<div class="roast__now" aria-live="polite"><strong id="roastName">Medium roast</strong><p id="roastText">Manis karamel dan kacang panggang yang seimbang. Enak untuk Aeropress maupun French press.</p></div>
<ul class="roast__matches" id="roastMatches"></ul>
<a class="btn btn--honey" id="roastLink" href="__P__products.html?roast=medium">Lihat semua medium roast</a>
</div>
</div>
</section>

<!-- FEATURED PRODUCTS PREVIEW -->
<section class="w-full py-16 md:py-24 bg-surface" id="katalog-kopi">
<div class="max-w-max-width mx-auto px-4 md:px-8">
<div class="flex flex-wrap items-end justify-between gap-4 mb-10">
<h2 class="text-3xl md:text-5xl text-espresso-dark font-bold tracking-tight">Pilihan minggu ini</h2>
<a href="__P__products.html" class="btn btn--line">Lihat semua produk</a>
</div>
<div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6" id="productsPreview">
{SKELL_HOME}
</div>
</div>
</section>

<!-- STORY -->
<section class="w-full py-16 md:py-24 bg-surface-container-lowest">
<div class="max-w-max-width mx-auto px-4 md:px-8 grid grid-cols-1 lg:grid-cols-12 gap-10 lg:gap-16 items-center">
<div class="lg:col-span-7 koma-reveal"><img src="__P__assets/img/story.avif" width="960" height="635" loading="lazy" alt="Biji kopi dari mentah hingga sangrai gelap, tersusun melingkar" class="w-full h-auto"/></div>
<div class="lg:col-span-5">
<h2 class="text-3xl md:text-4xl text-espresso-dark font-bold tracking-tight mb-5">Dari Kebun ke Cangkir, Satu Kisah Rasa Nusantara</h2>
<p class="text-base md:text-lg text-on-surface-variant leading-relaxed">Kami bekerja langsung bersama petani di enam pulau, dari Aceh Gayo dan Jawa Barat hingga Flores Bajawa. Setiap batch disangrai mingguan dalam jumlah kecil agar karakter asalnya utuh sampai ke cangkir Anda.</p>
</div>
</div>
</section>

<!-- WHAT YOU GET -->
<section class="w-full py-16 md:py-24 bg-surface-container-low">
<div class="max-w-max-width mx-auto px-4 md:px-8 grid grid-cols-1 lg:grid-cols-12 gap-8 lg:gap-16">
<h2 class="lg:col-span-4 text-3xl md:text-4xl text-espresso-dark font-bold tracking-tight">Yang Anda dapat di setiap pesanan</h2>
<dl class="lg:col-span-8 text-base md:text-lg">
<div class="grid sm:grid-cols-5 gap-1 sm:gap-6 pb-5"><dt class="sm:col-span-2 font-bold text-espresso-dark">Gratis ongkir</dt><dd class="sm:col-span-3 text-on-surface-variant">Untuk belanja mulai Rp 250.000.</dd></div>
<div class="grid sm:grid-cols-5 gap-1 sm:gap-6 py-5 border-t border-outline-variant"><dt class="sm:col-span-2 font-bold text-espresso-dark">Giling gratis</dt><dd class="sm:col-span-3 text-on-surface-variant">Biji utuh, atau digiling sesuai alat seduh favorit Anda.</dd></div>
<div class="grid sm:grid-cols-5 gap-1 sm:gap-6 py-5 border-t border-outline-variant"><dt class="sm:col-span-2 font-bold text-espresso-dark">Sangrai mingguan</dt><dd class="sm:col-span-3 text-on-surface-variant">Batch kecil supaya rasanya konsisten.</dd></div>
<div class="grid sm:grid-cols-5 gap-1 sm:gap-6 pt-5 border-t border-outline-variant"><dt class="sm:col-span-2 font-bold text-espresso-dark">Kemasan berkatup</dt><dd class="sm:col-span-3 text-on-surface-variant">Zipper foil dengan katup degassing yang menjaga aroma.</dd></div>
</dl>
</div>
</section>

<!-- TESTIMONIALS -->
<section class="w-full py-16 md:py-24 bg-surface">
<div class="max-w-max-width mx-auto px-4 md:px-8">
<h2 class="sr-only">Ulasan Komunitas KoMa</h2>
<div class="grid grid-cols-1 lg:grid-cols-12 gap-10 lg:gap-16">
<figure class="lg:col-span-7"><blockquote class="text-2xl md:text-4xl font-semibold leading-snug text-espresso-dark">"Gayo Anaerobic Natural-nya juara! Diseduh pakai V60 aroma apel merah dan madunya semerbak."</blockquote><figcaption class="mt-5 text-on-surface-variant"><strong class="text-espresso-dark">Dimas Pratama</strong>, home brewer di Bandung</figcaption></figure>
<div class="lg:col-span-5 grid gap-8 content-center">
<figure><blockquote class="text-lg leading-relaxed text-espresso-dark">"Signature Espresso Blend jadi andalan coffee shop saya. Crema tebal, manis dark chocolate stabil."</blockquote><figcaption class="mt-2 text-on-surface-variant"><strong class="text-espresso-dark">Sarah Amalia</strong>, pemilik coffee shop di Jakarta</figcaption></figure>
<figure><blockquote class="text-lg leading-relaxed text-espresso-dark">"Gilingan gratisnya rapi. Kalibrasi untuk Aeropress pas, ekstraksi manisnya maksimal."</blockquote><figcaption class="mt-2 text-on-surface-variant"><strong class="text-espresso-dark">Bambang Haryanto</strong>, manual brewer di Surabaya</figcaption></figure>
</div>
</div>
</div>
</section>
</main>
{FOOTER}
<script src="__P__assets/js/config.js"></script>
<script src="__P__assets/js/api.js"></script>
<script src="__P__assets/js/ui.js"></script><script src="__P__assets/js/auth.js"></script>
<script src="__P__assets/js/roast-drum.js"></script>
<script src="__P__assets/js/index-app.js"></script>

</body></html>'''

write_file('index.html', INDEX)

# ============================================================
# PRODUCTS.HTML
# ============================================================
PRODUCTS = head("Produk") + f'''
<body class="bg-background font-body-md text-on-surface antialiased">
{NAVBAR}
<main>
<!-- PAGE HEADER -->
<section class="w-full bg-surface-container-low pt-12 md:pt-16 pb-8 px-4 md:px-8">
<div class="max-w-max-width mx-auto">
<h1 class="text-4xl md:text-6xl text-espresso-dark font-bold tracking-tight">Koleksi Biji Kopi Nusantara</h1>
<p class="text-base md:text-lg text-on-surface-variant mt-4 mb-7 max-w-xl">Single origin dan blend, mentah atau sudah disangrai. Pilih produk untuk melihat rasa dan asalnya.</p>
<div class="koma-chips" role="group" aria-label="Tingkat sangrai">
<button type="button" class="koma-chip" data-roast-chip="all" aria-pressed="true">Semua</button>
<button type="button" class="koma-chip" data-roast-chip="light" aria-pressed="false"><i style="background:#C49258"></i>Light</button>
<button type="button" class="koma-chip" data-roast-chip="medium" aria-pressed="false"><i style="background:#844E28"></i>Medium</button>
<button type="button" class="koma-chip" data-roast-chip="dark" aria-pressed="false"><i style="background:#301C13"></i>Dark</button>
<button type="button" class="koma-chip" data-roast-chip="green" aria-pressed="false"><i style="background:#A9A77A"></i>Green beans</button>
</div>
</div>
</section>

<!-- SEARCH & FILTERS -->
<section class="w-full bg-white border-b border-outline-variant/30 py-6 px-4 md:px-8">
<div class="max-w-max-width mx-auto">
<div class="flex flex-col md:flex-row items-start md:items-end gap-4">
<div class="flex-1 w-full md:w-auto">
<label class="block text-xs font-bold uppercase tracking-wider text-on-surface-variant mb-1.5" for="searchInput">Cari Produk</label>
<div class="relative"><input id="searchInput" type="text" class="w-full bg-surface-container-low rounded-lg pl-10 pr-3 py-2.5 text-sm text-espresso-dark focus:outline-none focus:ring-2 focus:ring-roast-caramel/30 transition-all" placeholder="Cari nama, daerah, jenis..."/><span aria-hidden="true" class="material-symbols-outlined absolute left-3 top-3 text-on-surface-variant text-lg">search</span></div>
</div>
<div class="w-full md:w-auto">
<label class="block text-xs font-bold uppercase tracking-wider text-on-surface-variant mb-1.5" for="sortSelect">Urutkan</label>
<select id="sortSelect" class="w-full md:w-48 bg-surface-container-low rounded-lg px-3 py-2.5 text-sm text-espresso-dark focus:outline-none focus:ring-2 focus:ring-roast-caramel/30 cursor-pointer font-bold">
<option value="default">Pilih Urutan</option>
<option value="price-low">Harga Terendah</option>
<option value="price-high">Harga Tertinggi</option>
<option value="name-asc">A-Z Nama</option>
<option value="name-desc">Z-A Nama</option>
</select>
</div>
<div class="w-full md:w-auto">
<label class="block text-xs font-bold uppercase tracking-wider text-on-surface-variant mb-1.5" for="stockFilter">Stok</label>
<select id="stockFilter" class="w-full md:w-36 bg-surface-container-low rounded-lg px-3 py-2.5 text-sm text-espresso-dark focus:outline-none focus:ring-2 focus:ring-roast-caramel/30 cursor-pointer font-bold"><option value="all">Semua</option><option value="available">Tersedia</option></select>
</div>
<button id="resetFiltersBtn" class="px-4 py-2.5 rounded-lg bg-primary-container hover:bg-roast-deep text-on-primary font-bold text-sm transition-all flex items-center gap-1"><span class="material-symbols-outlined text-base">refresh</span>Reset Filter</button>
</div>
<p class="mt-3 text-sm text-on-surface-variant" role="status">Menampilkan <strong id="resultCount" class="text-espresso-dark">0</strong> produk</p>
</div>
</section>

<!-- PRODUCTS GRID -->
<section class="w-full py-12 px-4 md:px-8">
<div class="max-w-max-width mx-auto">
<h2 class="sr-only" id="productsHeading">Daftar produk</h2>
<div id="productsGrid" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-5">
{SKELL_GRID}
</div>
<div id="emptyState" class="text-center py-12 hidden">
<span class="material-symbols-outlined text-4xl text-outline-variant">inventory_2</span>
<p class="text-sm text-on-surface-variant mt-2 mb-4">Produk tidak ditemukan. Coba ubah filter atau cari kata kunci lain.</p>
<button id="resetEmptyBtn" class="px-4 py-2.5 rounded-lg bg-primary text-on-primary font-bold text-sm">Tampilkan Semua Produk</button>
</div>
</div>
</section>
</main>
{FOOTER}
<script src="__P__assets/js/config.js"></script>
<script src="__P__assets/js/api.js"></script>
<script src="__P__assets/js/ui.js"></script><script src="__P__assets/js/auth.js"></script>

<script src="__P__assets/js/products-app.js"></script>
</body></html>'''

write_file('pages/products.html', PRODUCTS)

# ============================================================
# CART.HTML
# ============================================================
CART = head("Keranjang Belanja - KoMa Specialty Coffee") + f'''
<body class="bg-background font-body-md text-on-surface antialiased">
{NAVBAR}
<main>
<!-- Free Shipping Banner -->
<section class="w-full max-w-max-width mx-auto px-4 md:px-8 py-4">
<div class="bg-surface-container-low rounded-xl p-4 md:p-6 shadow-sm relative overflow-hidden">
<div class="absolute -right-12 -bottom-12 w-48 h-48 bg-primary/5 rounded-full blur-2xl pointer-events-none"></div>
<div class="flex flex-col md:flex-row md:items-center justify-between gap-3 mb-3">
<div class="flex items-center gap-2"><span class="material-symbols-outlined text-primary text-2xl" style="font-variation-settings:'FILL' 1">local_shipping</span><div><h1 class="text-lg font-bold text-on-surface">Keranjang Belanja Kopi Anda <span class="font-normal text-on-surface-variant text-sm" id="cartHeaderCountLabel"></span></h1><p class="text-xs text-on-surface-variant mt-0.5"><span id="shippingHint" role="status">Memuat keranjang...</span></p></div></div>
<div class="shrink-0 flex items-center gap-2 bg-surface-container px-3 py-1.5 rounded-lg"><span aria-hidden="true" class="material-symbols-outlined text-golden-amber text-base">verified</span><span class="text-xs uppercase tracking-wide text-on-surface font-bold">Roast to Order Guarantee</span></div>
</div>
<div class="mt-2"><div class="flex justify-between items-center text-xs text-on-surface-variant mb-1"><span>Terkumpul: Rp <span id="shippingProgress">0</span></span><span class="text-primary font-bold">Target: Rp 250.000</span></div><div class="w-full bg-latte-crema h-2 rounded-full overflow-hidden"><div class="bg-primary h-full rounded-full" id="shippingBar"></div></div></div>
</div>
</section>

<!-- Main Content -->
<section class="w-full max-w-max-width mx-auto px-4 md:px-8 py-4 pb-16">
<div class="grid grid-cols-1 lg:grid-cols-12 gap-6 lg:gap-8 items-start">
<!-- Left: Cart Items -->
<div class="lg:col-span-7 xl:col-span-8 space-y-4">
<div class="flex items-center justify-between px-1"><span class="text-xs tracking-wider uppercase text-on-surface-variant font-bold">Daftar Biji Kopi & Peralatan</span><button class="text-on-surface-variant hover:text-error transition-colors text-xs flex items-center gap-1" id="clearCartBtn" type="button"><span class="material-symbols-outlined text-sm">delete_sweep</span><span>Kosongkan Keranjang</span></button></div>
<div id="cartItemsList" class="space-y-4" aria-busy="true">
<!-- Placeholders until JS renders the cart -->
<div class="cart-row cart-row--loading" aria-hidden="true"><span class="cart-row__img"></span><span class="cart-row__line"></span></div>
<div class="cart-row cart-row--loading" aria-hidden="true"><span class="cart-row__img"></span><span class="cart-row__line"></span></div>
</div>
<div id="emptyCartState" class="hidden bg-surface-container-lowest rounded-xl p-8 text-center shadow-sm">
<span class="material-symbols-outlined text-4xl text-outline-variant">shopping_bag</span>
<p class="text-sm text-on-surface-variant mt-2 mb-4">Keranjang Anda masih kosong. Mulai jelajahi biji kopi specialty kami!</p>
<a href="__P__products.html" class="inline-flex items-center gap-2 bg-primary text-on-primary font-bold text-sm px-6 py-3 rounded-lg hover:bg-roast-deep transition-colors"><span class="material-symbols-outlined text-lg">shopping_cart</span>Jelajahi Produk</a>
</div>
</div>
<!-- Right: Order Summary -->
<aside class="lg:col-span-5 xl:col-span-4 space-y-4 sticky top-20">
<div class="bg-surface-container-lowest rounded-xl p-6 shadow-md">
<h2 class="text-lg font-bold text-on-surface mb-4">Ringkasan Pesanan</h2>
<div class="space-y-2.5 text-sm text-on-surface">
<div class="flex justify-between"><span class="text-on-surface-variant">Subtotal Produk</span><span class="font-semibold" id="cartSubtotal">-</span></div>
<div class="flex justify-between text-primary hidden" id="discountRow"><span class="flex items-center gap-1"><span>Diskon Kupon</span></span><span class="font-bold" id="discountAmount">-Rp 0</span></div>
<div class="flex justify-between"><span class="text-on-surface-variant">Estimasi Ongkir</span><span class="text-processing-leaf font-bold" id="shippingCost">-</span></div>
</div>
<div class="mt-4 pt-4 bg-surface-container-low -mx-6 px-6 py-3 flex justify-between items-baseline">
<div><span class="text-xs uppercase tracking-wider text-on-surface-variant block">Total Pembayaran</span></div>
<span class="text-xl font-extrabold text-primary" id="cartTotal">-</span>
</div>
<form id="checkoutForm" class="mt-4 space-y-3"><label class="block text-xs font-semibold text-espresso-mid" for="shippingAddress">Alamat pengiriman</label><textarea id="shippingAddress" required class="w-full rounded-lg bg-latte-foam text-espresso-dark text-sm p-3 placeholder-outline-variant focus:outline-none focus:bg-surface-container-lowest focus:ring-2 focus:ring-roast-caramel/30 transition-all" rows="2" placeholder="Jalan, nomor rumah, kota"></textarea><label class="block text-xs font-semibold text-espresso-mid" for="paymentMethod">Metode pembayaran</label><select id="paymentMethod" class="w-full rounded-lg bg-latte-foam text-espresso-dark text-sm p-3 focus:outline-none focus:bg-surface-container-lowest focus:ring-2 focus:ring-roast-caramel/30 transition-all"><option>Bank Transfer</option><option>QRIS</option><option>Cash on Delivery</option></select><p id="cartMessage" role="status" class="text-xs text-error"></p><button type="submit" disabled class="w-full bg-primary hover:bg-roast-deep text-on-primary py-3 rounded-lg font-bold transition-colors disabled:opacity-60">Proses Checkout</button></form>
<div class="mt-4 pt-2 text-center"><span class="text-[10px] font-bold uppercase tracking-widest text-outline block mb-2">Metode Pembayaran</span><div class="flex items-center justify-center flex-wrap gap-1.5 text-[10px] text-on-surface font-bold"><span class="px-2 py-1 bg-surface-container rounded">QRIS</span><span class="px-2 py-1 bg-surface-container rounded">GoPay</span><span class="px-2 py-1 bg-surface-container rounded">OVO</span><span class="px-2 py-1 bg-surface-container rounded">BCA VA</span></div></div>
</div>
</aside>
</div>
</section>
</main>
{FOOTER}
<script src="__P__assets/js/config.js"></script>
<script src="__P__assets/js/api.js"></script>
<script src="__P__assets/js/ui.js"></script><script src="__P__assets/js/auth.js"></script>

<script src="__P__assets/js/cart-app.js"></script>
</body></html>'''

write_file('pages/cart.html', CART)

# ============================================================
# LOGIN.HTML
# ============================================================
LOGIN = head("Masuk - KoMa Specialty Coffee") + f'''
<body class="bg-background font-body-md text-on-surface antialiased">
<main class="w-full max-w-max-width mx-auto px-4 md:px-8 py-8 md:py-16">
<div class="grid grid-cols-1 lg:grid-cols-12 gap-6 items-stretch min-h-[640px]">
<!-- Left: Login Form -->
<div class="lg:col-span-7 flex flex-col justify-between bg-surface-container-lowest rounded-2xl p-6 sm:p-8 md:p-12 shadow-xl shadow-espresso-dark/5">
<div>
<div class="flex items-center justify-between gap-3 mb-8">
<div class="flex items-center gap-2"><span class="inline-block w-2.5 h-2.5 rounded-full bg-roast-caramel animate-pulse"></span><span class="text-xs uppercase tracking-widest text-primary font-bold">Roastery Reserve Portal</span></div>
<a href="__P__index.html" class="text-primary font-bold text-lg tracking-tight">KoMa</a>
</div>
<div class="space-y-2 mb-8">
<h1 class="text-xl md:text-2xl text-espresso-dark font-extrabold tracking-tight">Selamat Datang Kembali di Komunitas KoMa</h1>
<p class="text-sm text-on-surface-variant max-w-xl">Masuk untuk mengakses alokasi micro-lot langka, profil seduh tersimpan, dan status pesanan sangrai Anda.</p>
</div>
<form class="space-y-4" id="komaLoginForm" onsubmit="event.preventDefault();">
<div class="space-y-1">
<label class="block text-sm font-semibold text-espresso-mid" for="identifier">Email atau Nama Pengguna</label>
<div class="relative"><span class="material-symbols-outlined absolute left-3 top-3.5 text-outline pointer-events-none">local_cafe</span><input autocomplete="username" spellcheck="false" class="w-full bg-surface-container-low focus:bg-surface-container-lowest text-on-surface text-sm pl-11 pr-4 py-3 rounded-xl outline-none transition-all placeholder:text-outline/60 focus:shadow-md focus:shadow-roast-caramel/10" id="identifier" placeholder="nama@email.com atau rianpratama" required type="text"/></div>
</div>
<div class="space-y-1">
<div class="flex items-center justify-between"><label class="block text-sm font-semibold text-espresso-mid" for="password">Kata Sandi</label></div>
<div class="relative"><span class="material-symbols-outlined absolute left-3 top-3.5 text-outline pointer-events-none">lock</span><input autocomplete="current-password" class="w-full bg-surface-container-low focus:bg-surface-container-lowest text-on-surface text-sm pl-11 pr-14 py-3 rounded-xl outline-none transition-all placeholder:text-outline/60 focus:shadow-md focus:shadow-roast-caramel/10" id="password" placeholder="••••••••" required type="password"/><button aria-controls="password" aria-label="Tampilkan kata sandi" aria-pressed="false" class="absolute right-1 top-1 w-11 h-11 rounded-xl flex items-center justify-center text-outline hover:text-espresso-dark hover:bg-surface-container transition-colors" id="togglePasswordBtn" onclick="var p=document.getElementById('password');var i=document.getElementById('pwdEyeIcon');var show=p.type==='password';p.type=show?'text':'password';i.textContent=show?'visibility_off':'visibility';this.setAttribute('aria-label',show?'Sembunyikan kata sandi':'Tampilkan kata sandi');this.setAttribute('aria-pressed',String(show))" type="button"><span aria-hidden="true" class="material-symbols-outlined text-[20px]" id="pwdEyeIcon">visibility</span></button></div>
</div>
<button class="w-full bg-primary hover:bg-roast-deep text-on-primary font-bold text-sm py-3.5 px-4 rounded-xl transition-all shadow-md shadow-primary/25 hover:shadow-lg flex items-center justify-center gap-2" type="submit"><span id="btnLabel">Masuk ke Akun KoMa</span><span class="material-symbols-outlined text-lg">arrow_forward</span></button>
</form>
</div>
<div class="mt-8 pt-4 flex flex-wrap items-center justify-center gap-1.5 text-center"><span class="text-sm text-on-surface-variant">Belum memiliki akun KoMa?</span><a class="text-sm text-primary hover:text-roast-deep font-semibold underline underline-offset-4 transition-colors" href="__P__register.html">Daftar sebagai Member Komunitas</a></div>
</div>
<!-- Right: Member Benefits -->
<div class="lg:col-span-5 flex flex-col justify-between rounded-2xl overflow-hidden bg-espresso-dark text-inverse-on-surface relative shadow-xl shadow-espresso-dark/15">
<div class="absolute inset-0 bg-cover bg-center opacity-30 mix-blend-luminosity" style="background-image:url('__P__assets/img/coffe_trees.avif')"></div>
<div class="absolute inset-0 bg-gradient-to-t from-espresso-dark via-espresso-dark/80 to-espresso-dark/40"></div>
<div class="relative z-10 p-6 sm:p-8 flex flex-col h-full justify-between">
<div>
<div class="flex items-center justify-between gap-2 mb-6"><span class="inline-flex items-center gap-1.5 px-2 py-1 rounded-full bg-golden-honey/20 text-golden-honey text-xs font-semibold tracking-wider uppercase"><span aria-hidden="true" class="material-symbols-outlined text-[14px]">stars</span>Keistimewaan Eksklusif</span></div>
<h2 class="text-lg md:text-xl text-surface-container-lowest font-extrabold leading-tight mb-2">Keistimewaan Member KoMa</h2>
<p class="text-xs text-latte-crema/80 mb-6 leading-relaxed">Bergabung bersama kurator rasa dan barista profesional dari Aceh Gayo hingga Pegunungan Bintang Papua.</p>
<div class="space-y-3">
<div class="flex items-start gap-3 p-3 rounded-xl bg-surface-container-lowest/10 hover:bg-surface-container-lowest/15 transition-all"><div class="p-2 rounded-lg bg-roast-amber/30 text-golden-honey flex items-center justify-center shrink-0"><span aria-hidden="true" class="material-symbols-outlined text-[20px]">percent</span></div><div><h3 class="text-sm font-semibold text-surface-container-lowest">Diskon 10% Batch Sangrai</h3><p class="text-[11px] text-latte-crema/75">Alokasi istimewa setiap jadwal sangrai awal bulan.</p></div></div>
<div class="flex items-start gap-3 p-3 rounded-xl bg-surface-container-lowest/10 hover:bg-surface-container-lowest/15 transition-all"><div class="p-2 rounded-lg bg-processing-leaf/30 text-tertiary-fixed flex items-center justify-center shrink-0"><span class="material-symbols-outlined text-[20px]">tune</span></div><div><h3 class="text-sm font-semibold text-surface-container-lowest">Free Grind Customization</h3><p class="text-[11px] text-latte-crema/75">Pilihan gilingan presisi dari Whole Bean hingga Espresso.</p></div></div>
<div class="flex items-start gap-3 p-3 rounded-xl bg-surface-container-lowest/10 hover:bg-surface-container-lowest/15 transition-all"><div class="p-2 rounded-lg bg-golden-honey/30 text-golden-honey flex items-center justify-center shrink-0"><span aria-hidden="true" class="material-symbols-outlined text-[20px]">table_bar</span></div><div><h3 class="text-sm font-semibold text-surface-container-lowest">Akses Tasting Table</h3><p class="text-[11px] text-latte-crema/75">Sesi cupping privat bulanan bersama Q-Grader KoMa.</p></div></div>
</div>
</div>
<div class="mt-6 pt-4 bg-espresso-mid/80 rounded-xl p-3 flex items-center justify-between">
<div class="flex items-center gap-2"><div class="w-8 h-8 rounded-lg bg-roast-caramel/30 flex items-center justify-center text-golden-honey"><span aria-hidden="true" class="material-symbols-outlined text-sm">verified</span></div><div><p class="text-xs text-surface-container-lowest font-bold">100% Direct-Trade Origin</p><p class="text-[10px] text-latte-crema/70">Transparansi rantai pasok kopi Nusantara</p></div></div>
<div class="flex items-center gap-1"><span class="w-2 h-2 rounded-full bg-golden-honey"></span><span class="w-2 h-2 rounded-full bg-golden-honey"></span><span class="w-2 h-2 rounded-full bg-golden-honey"></span><span class="w-2 h-2 rounded-full bg-golden-honey/40"></span><span class="w-2 h-2 rounded-full bg-golden-honey/20"></span></div>
</div>
</div>
</div>
</div>
</div>
</main>
<script src="__P__assets/js/config.js"></script><script src="__P__assets/js/api.js"></script><script src="__P__assets/js/ui.js"></script><script src="__P__assets/js/auth.js"></script>
</body></html>'''

write_file('pages/login.html', LOGIN)

# ============================================================
# REGISTER.HTML
# ============================================================
REGISTER = head("Daftar Member - KoMa Specialty Coffee") + f'''
<body class="bg-background font-body-md text-on-surface antialiased">
<main class="w-full max-w-max-width mx-auto px-4 md:px-8 py-8 md:py-16">
<div class="grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
<!-- Left: Registration Form -->
<div class="lg:col-span-7 flex flex-col">
<div class="mb-6">
<div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-surface-container-high text-roast-deep text-xs mb-3"><span class="material-symbols-outlined text-[14px]" style="font-variation-settings:'FILL' 1">stars</span><span class="uppercase tracking-wider font-bold">Akses Eksklusif Kurasi Nusantara</span></div>
<h1 class="text-2xl md:text-3xl text-espresso-dark font-extrabold tracking-tight mb-2">Bergabung dengan Komunitas Penikmat Kopi KoMa</h1>
<p class="text-sm text-on-surface-variant">Dapatkan akses prioritas panen micro-lot Nusantara dan panduan seduh personal.</p>
</div>
<div class="bg-surface-container-lowest rounded-xl p-6 md:p-8 shadow-sm">
<form class="space-y-4" id="komaRegisterForm" >
<div><label class="block text-sm font-semibold text-espresso-mid mb-1" for="reg-fullname">Nama Pengguna</label><div class="relative"><span class="material-symbols-outlined absolute left-3 top-3 text-outline text-[18px]">person</span><input class="w-full pl-10 pr-4 py-2.5 rounded-lg bg-latte-foam text-espresso-dark text-sm placeholder-outline-variant focus:outline-none focus:bg-surface-container-lowest focus:ring-2 focus:ring-roast-caramel/30 transition-all" id="reg-fullname" placeholder="Contoh: rianpratama" autocomplete="username" required type="text"/></div></div>
<div><label class="block text-sm font-semibold text-espresso-mid mb-1" for="reg-email">Alamat Email Aktif</label><div class="relative"><span class="material-symbols-outlined absolute left-3 top-3 text-outline text-[18px]">mail</span><input autocomplete="email" spellcheck="false" class="w-full pl-10 pr-4 py-2.5 rounded-lg bg-latte-foam text-espresso-dark text-sm placeholder-outline-variant focus:outline-none focus:bg-surface-container-lowest focus:ring-2 focus:ring-roast-caramel/30 transition-all" id="reg-email" placeholder="rian.pratama@koma.id" required type="email"/></div></div>
<div><label class="block text-sm font-semibold text-espresso-mid mb-1" for="reg-phone">Nomor WhatsApp</label><div class="relative"><span class="material-symbols-outlined absolute left-3 top-3 text-outline text-[18px]">chat</span><input class="w-full pl-10 pr-4 py-2.5 rounded-lg bg-latte-foam text-espresso-dark text-sm placeholder-outline-variant focus:outline-none focus:bg-surface-container-lowest focus:ring-2 focus:ring-roast-caramel/30 transition-all" id="reg-phone" placeholder="0812 3456 7890" required type="tel"/></div></div>
<div class="grid grid-cols-1 md:grid-cols-2 gap-4">
<div><label class="block text-sm font-semibold text-espresso-mid mb-1" for="reg-password">Kata Sandi</label><div class="relative"><span class="material-symbols-outlined absolute left-3 top-3 text-outline text-[18px]">lock</span><input autocomplete="new-password" class="w-full pl-10 pr-4 py-2.5 rounded-lg bg-latte-foam text-espresso-dark text-sm placeholder-outline-variant focus:outline-none focus:bg-surface-container-lowest focus:ring-2 focus:ring-roast-caramel/30 transition-all" id="reg-password" placeholder="Min. 8 karakter" required type="password"/></div></div>
<div><label class="block text-sm font-semibold text-espresso-mid mb-1" for="reg-confirm">Konfirmasi Kata Sandi</label><div class="relative"><span class="material-symbols-outlined absolute left-3 top-3 text-outline text-[18px]">lock_reset</span><input autocomplete="new-password" class="w-full pl-10 pr-4 py-2.5 rounded-lg bg-latte-foam text-espresso-dark text-sm placeholder-outline-variant focus:outline-none focus:bg-surface-container-lowest focus:ring-2 focus:ring-roast-caramel/30 transition-all" id="reg-confirm" placeholder="Ulangi kata sandi" required type="password"/></div></div>
</div>
<label class="flex items-start gap-2 cursor-pointer"><input class="mt-1 w-4 h-4 rounded text-roast-caramel accent-primary cursor-pointer" required type="checkbox"/><span class="text-sm text-on-surface-variant">Saya menyetujui <a class="text-primary font-semibold underline" href="#">Syarat & Ketentuan</a> dan Kebijakan Privasi KoMa.</span></label>
<button class="w-full py-3 px-4 rounded-lg bg-roast-caramel text-on-primary font-bold text-sm shadow-md hover:bg-roast-deep transition-all duration-200 flex items-center justify-center gap-2" type="submit"><span>Buat Akun Member KoMa</span><span class="material-symbols-outlined text-[16px]">arrow_forward</span></button>
<div class="pt-2 flex flex-col items-center gap-2 text-center">
<div class="inline-flex items-center gap-1.5 text-processing-leaf text-xs bg-latte-foam px-3 py-1 rounded-full"><span class="material-symbols-outlined text-[14px]" style="font-variation-settings:'FILL' 1">verified_user</span><span>100% Data Anda Aman</span></div>
<p class="text-sm text-on-surface-variant mt-1">Sudah punya akun? <a class="text-primary font-semibold hover:text-roast-deep underline underline-offset-4" href="__P__login.html">Masuk di sini</a></p>
</div>
</form>
</div>
</div>
<!-- Right: Benefits -->
<div class="lg:col-span-5 flex flex-col space-y-4 lg:pt-2">
<div class="relative rounded-xl overflow-hidden shadow-md bg-surface-container-high">
<img class="w-full h-56 object-cover" src="__P__assets/img/story.avif" alt="KoMa Coffee" onerror="this.style.display='none'"/>
<div class="absolute inset-0 bg-gradient-to-t from-espresso-dark/85 via-espresso-dark/30 to-transparent p-6 flex flex-col justify-end"><span class="text-xs uppercase tracking-widest text-golden-honey mb-1 font-bold">Tradisi & Sains Seduh</span><h3 class="text-lg font-extrabold tracking-tight text-latte-foam">Sensasi Tiap Tetes Karakter Tanah Nusantara</h3></div>
</div>
<div class="bg-surface-container-lowest rounded-xl p-6 shadow-sm space-y-4">
<div class="text-sm font-bold text-espresso-dark flex items-center gap-2"><span class="material-symbols-outlined text-roast-caramel">workspace_premium</span><span>Keistimewaan Member KoMa</span></div>
<div class="space-y-3">
<div class="flex items-start gap-3 p-3 rounded-lg bg-surface-container-low/70 hover:bg-surface-container-low transition-colors"><div class="p-2 rounded-lg bg-surface-container-highest text-roast-deep shrink-0"><span class="material-symbols-outlined text-[18px]">agriculture</span></div><div><h4 class="text-xs font-bold text-espresso-dark">Akses Micro-lot Langka</h4><p class="text-[11px] text-on-surface-variant">Batch terbatas dari dataran tinggi sebelum dirilis publik.</p></div></div>
<div class="flex items-start gap-3 p-3 rounded-lg bg-surface-container-low/70 hover:bg-surface-container-low transition-colors"><div class="p-2 rounded-lg bg-surface-container-highest text-roast-deep shrink-0"><span class="material-symbols-outlined text-[18px]">local_shipping</span></div><div><h4 class="text-xs font-bold text-espresso-dark">Roast-to-Order Priority</h4><p class="text-[11px] text-on-surface-variant">Biji disangrai maksimal 48 jam sebelum dikirim.</p></div></div>
<div class="flex items-start gap-3 p-3 rounded-lg bg-surface-container-low/70 hover:bg-surface-container-low transition-colors"><div class="p-2 rounded-lg bg-surface-container-highest text-roast-deep shrink-0"><span class="material-symbols-outlined text-[18px]">menu_book</span></div><div><h4 class="text-xs font-bold text-espresso-dark">Personalized Brew Guide</h4><p class="text-[11px] text-on-surface-variant">Konsultasi resep langsung dari Q-Grader bersertifikat.</p></div></div>
</div>
</div>
</div>
</div>
</main>
<script src="__P__assets/js/config.js"></script><script src="__P__assets/js/api.js"></script><script src="__P__assets/js/ui.js"></script><script src="__P__assets/js/auth.js"></script>

</body></html>'''

write_file('pages/register.html', REGISTER)

# ============================================================
# DASHBOARD_CUST.HTML
# ============================================================
DASH_CUST = head("Dashboard Pelanggan - KoMa Specialty Coffee") + f'''
<body class="bg-background font-body-md text-on-surface antialiased">
{NAVBAR}
<main class="w-full max-w-max-width mx-auto px-4 md:px-8 py-8 space-y-6">
<div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
<div class="space-y-1"><div class="flex items-center gap-2 text-roast-amber"><span class="material-symbols-outlined text-sm" style="font-variation-settings:'FILL' 1">person</span><span class="text-xs uppercase tracking-wider font-bold">Member Portal</span></div><h1 class="text-xl text-espresso-dark font-extrabold tracking-tight">Dashboard Pelanggan</h1><p class="text-sm text-on-surface-variant">Selamat datang kembali! Kelola pesanan dan profil Anda.</p></div>
<button type="button" data-logout class="btn btn--line">Keluar</button>
</div>
<!-- KPI Cards -->
<div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
<div class="bg-surface-container-lowest p-4 rounded-xl shadow-sm hover:-translate-y-1 transition-transform"><div class="flex items-center justify-between mb-3"><span class="text-xs uppercase tracking-wider font-bold text-on-surface-variant">Total Pesanan</span><div class="w-8 h-8 rounded-lg bg-surface-container-high text-primary flex items-center justify-center"><span class="material-symbols-outlined text-base">shopping_bag</span></div></div><div class="text-xl font-extrabold text-espresso-dark" id="stat-total-orders">-</div><div class="text-xs text-on-surface-variant mt-1">Selama menjadi member</div></div>
<div class="bg-surface-container-lowest p-4 rounded-xl shadow-sm hover:-translate-y-1 transition-transform"><div class="flex items-center justify-between mb-3"><span class="text-xs uppercase tracking-wider font-bold text-on-surface-variant">Total Pengeluaran</span><div class="w-8 h-8 rounded-lg bg-surface-container-high text-secondary flex items-center justify-center"><span class="material-symbols-outlined text-base">payments</span></div></div><div class="text-xl font-extrabold text-espresso-dark" id="stat-total-spent">-</div><div class="text-xs text-on-surface-variant mt-1">Selama menjadi member</div></div>
<div class="bg-surface-container-lowest p-4 rounded-xl shadow-sm hover:-translate-y-1 transition-transform"><div class="flex items-center justify-between mb-3"><span class="text-xs uppercase tracking-wider font-bold text-on-surface-variant">Item di Keranjang</span><div class="w-8 h-8 rounded-lg bg-surface-container-high text-golden-amber flex items-center justify-center"><span aria-hidden="true" class="material-symbols-outlined text-base">shopping_cart</span></div></div><div class="text-xl font-extrabold text-espresso-dark" id="stat-cart-items">-</div><div class="text-xs text-on-surface-variant mt-1"><a href="__P__cart.html" class="text-primary hover:text-roast-deep font-bold">Lihat keranjang</a></div></div>
<div class="bg-surface-container-lowest p-4 rounded-xl shadow-sm hover:-translate-y-1 transition-transform"><div class="flex items-center justify-between mb-3"><span class="text-xs uppercase tracking-wider font-bold text-on-surface-variant">Transaksi Berhasil</span><div class="w-8 h-8 rounded-lg bg-surface-container-high text-roast-caramel flex items-center justify-center"><span class="material-symbols-outlined text-base">favorite</span></div></div><div class="text-xl font-extrabold text-espresso-dark" id="stat-success-orders">-</div><div class="text-xs text-on-surface-variant mt-1">Sudah dibayar</div></div>
</div>
<!-- Recent Orders -->
<div class="bg-surface-container-lowest rounded-xl p-6 shadow-sm">
<div class="flex items-center justify-between mb-4 pb-3"><div><div class="text-xs uppercase font-bold text-roast-amber tracking-wider">Riwayat Terbaru</div><h2 class="text-lg font-bold text-espresso-dark">Pesanan Saya</h2></div></div>
<div class="overflow-x-auto">
<table class="w-full text-sm text-left"><thead><tr class="bg-surface-container-low text-on-surface-variant text-xs uppercase tracking-wider"><th class="py-3 px-3 rounded-l-lg">ID Pesanan</th><th class="py-3 px-3">Produk</th><th class="py-3 px-3">Tanggal</th><th class="py-3 px-3">Total</th><th class="py-3 px-3 rounded-r-lg">Status</th></tr></thead>
<tbody class="divide-y divide-surface-container-low" id="recent-orders-body">
<tr><td colspan="5" class="py-6 px-3 text-on-surface-variant">Memuat pesanan...</td></tr>
</tbody></table>
</div>
</div>
</main>
{FOOTER}
<script src="__P__assets/js/config.js"></script><script src="__P__assets/js/api.js"></script><script src="__P__assets/js/ui.js"></script><script src="__P__assets/js/auth.js"></script>
<script src="__P__assets/js/dashboard-cust.js"></script>
</body></html>'''

write_file('pages/dashboard-cust.html', DASH_CUST)

# ============================================================
# DASHBOARD_ADMIN.HTML
# ============================================================
DASH_ADMIN = head("Dashboard Admin - KoMa Roastery") + f'''
<body class="bg-background font-body-md text-on-surface antialiased">
{NAVBAR}
<main class="w-full max-w-max-width mx-auto px-4 md:px-8 py-8 space-y-6">
<div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
<div class="space-y-1"><div class="flex items-center gap-2 text-roast-amber"><span class="material-symbols-outlined text-sm" style="font-variation-settings:'FILL' 1">tune</span><span class="text-xs uppercase tracking-wider font-bold">Roastery Operations & Control Hub</span></div><h1 class="text-xl text-espresso-dark font-extrabold tracking-tight">KoMa Roastery Management & Batch Control</h1><div class="flex items-center gap-2 text-sm text-on-surface-variant"><span class="material-symbols-outlined text-base">calendar_today</span><span id="current-date">Loading...</span></div></div>
<button type="button" data-logout class="btn btn--line">Keluar</button>
</div>
<!-- KPI Cards -->
<div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
<div class="bg-surface-container-lowest p-4 rounded-xl shadow-sm hover:-translate-y-1 transition-transform"><div class="flex items-center justify-between mb-3"><span class="text-xs uppercase tracking-wider font-bold text-on-surface-variant">Total Omset</span><div class="w-8 h-8 rounded-lg bg-surface-container-high text-primary flex items-center justify-center"><span class="material-symbols-outlined text-base">payments</span></div></div><div class="text-lg font-extrabold text-espresso-dark" id="stat-revenue">-</div><div class="text-xs text-on-surface-variant mt-1">Semua pesanan, tanpa yang batal</div></div>
<div class="bg-surface-container-lowest p-4 rounded-xl shadow-sm hover:-translate-y-1 transition-transform"><div class="flex items-center justify-between mb-3"><span class="text-xs uppercase tracking-wider font-bold text-on-surface-variant">Total Pengguna</span><div class="w-8 h-8 rounded-lg bg-surface-container-high text-secondary flex items-center justify-center"><span class="material-symbols-outlined text-base">group</span></div></div><div class="text-lg font-extrabold text-espresso-dark" id="stat-total-users">-</div><div class="text-xs text-on-surface-variant mt-1">Akun terdaftar</div></div>
<div class="bg-surface-container-lowest p-4 rounded-xl shadow-sm hover:-translate-y-1 transition-transform"><div class="flex items-center justify-between mb-3"><span class="text-xs uppercase tracking-wider font-bold text-on-surface-variant">Pesanan Pending</span><div class="w-8 h-8 rounded-lg bg-surface-container-high text-roast-caramel flex items-center justify-center"><span class="material-symbols-outlined text-base">inventory_2</span></div></div><div class="text-lg font-extrabold text-espresso-dark" id="stat-pending-orders">-</div><div class="text-xs text-on-surface-variant mt-1">Menunggu diproses</div></div>
<div class="bg-surface-container-lowest p-4 rounded-xl shadow-sm hover:-translate-y-1 transition-transform"><div class="flex items-center justify-between mb-3"><span class="text-xs uppercase tracking-wider font-bold text-on-surface-variant">Produk Stok Rendah</span><div class="w-8 h-8 rounded-lg bg-surface-container-high text-processing-leaf flex items-center justify-center"><span class="material-symbols-outlined text-base">warehouse</span></div></div><div class="text-lg font-extrabold text-espresso-dark" id="stat-low-stock">-</div><div class="text-xs text-on-surface-variant mt-1">Perlu restock</div></div>
</div>
<!-- Orders Table -->
<div class="bg-surface-container-lowest rounded-xl p-6 shadow-sm">
<div class="flex flex-col md:flex-row md:items-center justify-between gap-3 mb-4 pb-3"><div><div class="text-xs uppercase font-bold text-roast-amber tracking-wider">Antrian Pesanan</div><h2 class="text-lg font-bold text-espresso-dark">Manajemen Pesanan Terbaru</h2></div></div>
<div class="overflow-x-auto">
<table class="admin-orders w-full text-sm text-left"><thead><tr class="bg-surface-container-low text-on-surface-variant text-xs uppercase tracking-wider"><th class="py-3 px-3 rounded-l-lg">ID</th><th class="py-3 px-3">Pembeli</th><th class="py-3 px-3">Produk</th><th class="py-3 px-3">Total</th><th class="py-3 px-3">Status</th><th class="py-3 px-3 rounded-r-lg">Aksi</th></tr></thead>
<tbody class="divide-y divide-surface-container-low" id="admin-orders-body">
<tr><td colspan="6" class="py-6 px-3 text-on-surface-variant">Memuat pesanan...</td></tr>
</tbody></table>
</div>
<button type="button" id="admin-more-orders" class="btn btn--line mt-4" hidden>Muat lebih banyak</button>
</div>
<!-- Stock Table -->
<div class="bg-surface-container-lowest rounded-xl p-6 shadow-sm">
<div class="flex flex-col md:flex-row md:items-end justify-between gap-3 mb-4 pb-3"><div><div class="text-xs uppercase font-bold text-roast-amber tracking-wider">Gudang</div><h2 class="text-lg font-bold text-espresso-dark">Stok Produk</h2><p class="text-xs text-on-surface-variant mt-1">Stok paling sedikit di atas. Toko menampilkan angka baru dalam sekitar satu menit.</p></div>
<div><label class="block text-xs font-semibold text-espresso-mid mb-1" for="stock-search">Cari produk</label><input id="stock-search" type="search" class="w-full md:w-64 bg-surface-container-low rounded-lg px-3 py-2.5 text-sm text-espresso-dark focus:outline-none focus:ring-2 focus:ring-roast-caramel/30" placeholder="Nama produk"/></div></div>
<div class="overflow-x-auto">
<table class="w-full text-sm text-left"><thead><tr class="bg-surface-container-low text-on-surface-variant text-xs uppercase tracking-wider"><th class="py-3 px-3 rounded-l-lg">Produk</th><th class="py-3 px-3">Stok sekarang</th><th class="py-3 px-3 rounded-r-lg">Stok baru</th></tr></thead>
<tbody class="divide-y divide-surface-container-low" id="admin-stock-body">
<tr><td colspan="3" class="py-6 px-3 text-on-surface-variant">Memuat stok...</td></tr>
</tbody></table>
</div>
</div>
</main>
{FOOTER}
<script src="__P__assets/js/config.js"></script><script src="__P__assets/js/api.js"></script><script src="__P__assets/js/ui.js"></script><script src="__P__assets/js/auth.js"></script>
<script src="__P__assets/js/dashboard-admin.js"></script>
<script>
var now=new Date();var d=document.getElementById('current-date');if(d){{var days=['Minggu','Senin','Selasa','Rabu','Kamis','Jumat','Sabtu'];var months=['Januari','Februari','Maret','April','Mei','Juni','Juli','Agustus','September','Oktober','November','Desember'];d.textContent=days[now.getDay()]+', '+now.getDate()+' '+months[now.getMonth()]+' '+now.getFullYear();}}
</script>
</body></html>'''

write_file('pages/dashboard-admin.html', DASH_ADMIN)

print("\nAll files generated successfully!")
