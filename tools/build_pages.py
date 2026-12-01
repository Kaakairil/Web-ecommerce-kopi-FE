#!/usr/bin/env python3
"""Generate all HTML pages for KoMa Coffee e-commerce matching reference design."""
import os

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
        "display-lg": ["Epilogue", "sans-serif"],
        "headline-xl": ["Epilogue", "sans-serif"],
        "headline-lg": ["Epilogue", "sans-serif"],
        "headline-md": ["Epilogue", "sans-serif"],
        "headline-sm": ["Epilogue", "sans-serif"],
        "body-lg": ["Plus Jakarta Sans", "sans-serif"],
        "body-md": ["Plus Jakarta Sans", "sans-serif"],
        "body-sm": ["Plus Jakarta Sans", "sans-serif"],
        "label-lg": ["Plus Jakarta Sans", "sans-serif"],
        "label-md": ["Plus Jakarta Sans", "sans-serif"],
        "label-sm": ["Plus Jakarta Sans", "sans-serif"]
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
<html lang="id"><head><meta charset="utf-8"/><meta content="width=device-width, initial-scale=1.0" name="viewport"/><title>{title}</title><link href="https://fonts.googleapis.com" rel="preconnect"/><link crossorigin="" href="https://fonts.gstatic.com" rel="preconnect"/><link href="https://fonts.googleapis.com/css2?family=Epilogue:wght@600;700&family=Plus+Jakarta+Sans:wght@400;600;700&display=swap" rel="stylesheet"/><link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@24,400,0,0" rel="stylesheet"/><link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&display=swap" rel="stylesheet"/><style>@layer base{{html,body{{margin:0;padding:0;}}body{{overscroll-behavior:none;}}main>:first-child{{margin-top:0!important;}}main>:last-child{{margin-bottom:0!important;}}}}html{{scrollbar-width:none;}}@supports not (scrollbar-color: auto){{::-webkit-scrollbar{{display:none;}}}}</style><script src="https://cdn.tailwindcss.com"></script><script id="tailwind-config">{TW_CONFIG}</script></head>'''

NAVBAR = '''<nav class="sticky top-0 z-50 w-full bg-surface/90 backdrop-blur-xl border-b border-outline-variant/30 shadow-sm">
<div class="max-w-max-width mx-auto px-4 md:px-8 h-16 flex items-center justify-between gap-4">
<a class="flex items-center gap-2 flex-shrink-0 group" href="__P__index.html">
<img src="__P__assets/img/koma-logo.png" alt="KoMa" class="h-9 w-auto object-contain transition-transform duration-300 group-hover:scale-105" onerror="this.style.display='none';this.nextElementSibling.style.display='flex'"/>
<div class="items-center gap-1 hidden"><span class="font-bold text-lg text-primary tracking-tight">Ko</span><span class="font-bold text-lg text-espresso-dark tracking-tight">Ma</span></div>
</a>
<div class="hidden lg:flex items-center gap-1 font-semibold text-sm text-on-surface-variant">
<a class="px-3 py-2 rounded-lg hover:text-primary hover:bg-surface-container transition-all" href="__P__index.html">Beranda</a>
<a class="px-3 py-2 rounded-lg hover:text-primary hover:bg-surface-container transition-all" href="__P__products.html">Produk</a>
</div>
<div class="flex items-center gap-2 sm:gap-3">
<button class="p-2 rounded-full hover:bg-surface-container text-espresso-dark transition-colors" id="account-btn" onclick="location.href='__P__login.html'">
<span class="material-symbols-outlined text-xl">person</span>
</button>
<a class="relative flex items-center gap-2 bg-surface-container-low hover:bg-surface-container px-3 py-2 rounded-full border border-outline-variant/30 text-espresso-dark transition-colors" href="__P__cart.html">
<span class="material-symbols-outlined text-xl text-primary">shopping_bag</span>
<span class="hidden sm:inline font-bold text-xs">Keranjang</span>
<span class="w-5 h-5 rounded-full bg-primary text-on-primary text-[11px] font-bold flex items-center justify-center" id="cartCount">0</span>
</a>
<button class="lg:hidden p-2 rounded-xl hover:bg-surface-container text-espresso-dark" onclick="document.getElementById('mobile-nav').classList.toggle('hidden')">
<span class="material-symbols-outlined text-2xl">menu</span>
</button>
</div>
</div>
</nav>'''

FOOTER = '''<footer class="w-full bg-espresso-dark text-surface-container-lowest mt-16">
<div class="max-w-max-width mx-auto px-4 md:px-8 pt-16 pb-8">
<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8 pb-12">
<div class="space-y-4">
<div class="flex items-center gap-2"><img src="__P__assets/img/koma-logo.png" alt="KoMa" class="h-8 w-auto brightness-0 invert object-contain" onerror="this.style.display='none'"/><span class="font-bold text-lg text-surface-container-lowest">KoMa</span></div>
<p class="text-sm text-outline-variant leading-relaxed">Biji kopi specialty Nusantara kurasi artisanal dengan transparansi rasa dari petani hingga cangkir Anda.</p>
</div>
<div class="space-y-4"><h4 class="font-bold text-golden-honey text-sm uppercase tracking-wider">Menu</h4><ul class="space-y-2 text-sm text-outline-variant"><li><a href="__P__index.html" class="hover:text-golden-honey transition-colors">Beranda</a></li><li><a href="__P__products.html" class="hover:text-golden-honey transition-colors">Produk</a></li><li><a href="__P__cart.html" class="hover:text-golden-honey transition-colors">Keranjang</a></li></ul></div>
<div class="space-y-4"><h4 class="font-bold text-golden-honey text-sm uppercase tracking-wider">Hubungi Kami</h4><ul class="space-y-2 text-sm text-outline-variant"><li>+62 812-3456-7890</li><li>info@komacoffee.com</li><li>Jakarta, Indonesia</li></ul></div>
<div class="space-y-4"><h4 class="font-bold text-golden-honey text-sm uppercase tracking-wider">Ikuti Kami</h4><div class="flex gap-2"><a href="#" class="w-9 h-9 rounded-full bg-white/10 flex items-center justify-center hover:bg-golden-honey/30 transition-colors text-sm">f</a><a href="#" class="w-9 h-9 rounded-full bg-white/10 flex items-center justify-center hover:bg-golden-honey/30 transition-colors text-sm">ig</a></div></div>
</div>
<div class="border-t border-white/10 pt-6 text-center text-xs text-outline-variant"><p>&copy; 2026 KoMa Specialty Coffee. Semua hak dilindungi.</p></div>
</div>
</footer>'''

def write_file(name, content):
    # __P__ prefixes page links ('' from pages/, 'pages/' from root);
    # __A__ prefixes shared assets and index.html ('../' from pages/, '' from root).
    in_pages = name.startswith('pages/')
    content = content.replace('__P__index.html', ('../' if in_pages else '') + 'index.html')
    content = content.replace('__P__assets/', '__A__assets/')
    content = content.replace('__P__', '' if in_pages else 'pages/')
    content = content.replace('__A__', '../' if in_pages else '')
    path = os.path.join(BASE, name)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"  Written: {name} ({len(content)} bytes)")

# ============================================================
# INDEX.HTML
# ============================================================
INDEX = head("KoMa Specialty Indonesian Coffee") + f'''
<body class="bg-background font-body-md text-on-surface antialiased">
{NAVBAR}
<main>
<!-- Toast Notification -->
<div class="fixed bottom-6 right-6 z-50 transform translate-y-20 opacity-0 transition-all duration-300 pointer-events-none flex items-center gap-3 bg-espresso-dark text-surface-container-lowest px-5 py-3.5 rounded-2xl shadow-2xl" id="cart-toast">
<span class="material-symbols-outlined text-golden-honey text-2xl">check_circle</span>
<div><p class="font-bold text-xs" id="toast-title">Berhasil ditambahkan!</p><p class="text-[11px] text-outline-variant" id="toast-desc">Biji kopi dimasukkan ke keranjang belanja.</p></div>
</div>

<!-- HERO SECTION -->
<section class="relative w-full overflow-hidden bg-gradient-to-b from-surface to-surface-container-low py-16 md:py-24">
<div class="max-w-max-width mx-auto px-4 md:px-8">
<div class="grid grid-cols-1 lg:grid-cols-12 gap-8 lg:gap-12 items-center">
<div class="lg:col-span-7 flex flex-col items-start">
<div class="inline-flex items-center gap-2 px-3 py-1 bg-surface-container rounded-full mb-4 shadow-sm">
<span class="w-2 h-2 rounded-full bg-golden-honey animate-pulse"></span>
<span class="font-bold text-xs uppercase tracking-wider text-primary">Panen Nusantara Terpilih - Specialty Grade</span>
</div>
<h1 class="text-3xl sm:text-4xl md:text-5xl text-espresso-dark font-extrabold tracking-tight leading-[1.1] mb-4">
Eksplorasi Keaslian <span class="text-primary italic">Rasa Kopi</span> Nusantara di Setiap Seduhan.
</h1>
<p class="text-base text-on-surface-variant max-w-xl mb-6">
Biji kopi <span class="text-espresso-dark font-semibold">100% Single Origin Specialty</span> disangrai artisanal setiap minggu dari lereng Aceh Gayo hingga tanah vulkanik Flores Bajawa. Nikmati kesegaran cupping grade tertinggi.
</p>
<div class="w-full max-w-lg bg-surface-container-lowest rounded-xl p-4 shadow-sm mb-6">
<div class="flex items-center justify-between text-xs uppercase text-on-surface-variant mb-2"><span class="font-bold">Spektrum Sangrai Presisi</span><span class="text-golden-honey font-bold">Light - Medium - Dark</span></div>
<div class="grid grid-cols-3 gap-2 text-center">
<div class="bg-surface-container-low p-2 rounded-lg hover:-translate-y-0.5 transition-transform"><div class="w-3 h-3 rounded-full bg-roast-amber mx-auto mb-1"></div><div class="text-xs font-bold text-espresso-dark">Light Roast</div><div class="text-[10px] text-on-surface-variant">Floral & Citric</div></div>
<div class="bg-surface-container-low p-2 rounded-lg hover:-translate-y-0.5 transition-transform"><div class="w-3 h-3 rounded-full bg-primary-container mx-auto mb-1"></div><div class="text-xs font-bold text-espresso-dark">Medium Roast</div><div class="text-[10px] text-on-surface-variant">Caramel & Nutty</div></div>
<div class="bg-surface-container-low p-2 rounded-lg hover:-translate-y-0.5 transition-transform"><div class="w-3 h-3 rounded-full bg-espresso-dark mx-auto mb-1"></div><div class="text-xs font-bold text-espresso-dark">Dark Roast</div><div class="text-[10px] text-on-surface-variant">Cocoa & Bold</div></div>
</div>
</div>
<div class="flex flex-wrap items-center gap-3 w-full sm:w-auto">
<a href="__P__products.html" class="w-full sm:w-auto inline-flex items-center justify-center gap-2 bg-primary-container hover:bg-roast-deep text-on-primary font-bold text-sm px-6 py-3 rounded-lg shadow-md hover:shadow-xl transition-all duration-300 hover:-translate-y-0.5">
<span class="material-symbols-outlined text-lg">local_mall</span><span>Beli Biji Kopi Segar</span>
</a>
<a href="__P__register.html" class="w-full sm:w-auto inline-flex items-center justify-center gap-2 bg-surface-container-lowest hover:bg-surface-container text-espresso-dark font-bold text-sm px-6 py-3 rounded-lg shadow-sm hover:shadow-md transition-all duration-300">
<span class="material-symbols-outlined text-golden-honey text-lg">tune</span><span>Jadi Member KoMa</span>
</a>
</div>
</div>
<div class="lg:col-span-5 relative">
<div class="relative rounded-2xl overflow-hidden shadow-2xl bg-espresso-dark p-2">
<div class="relative overflow-hidden rounded-xl aspect-[4/3] sm:aspect-square">
<img src="__P__assets/img/petik.jpeg" alt="Varietas Kopi KoMa" class="w-full h-full object-cover hover:scale-105 transition-transform duration-700"/>
<div class="absolute inset-0 bg-gradient-to-t from-espresso-dark/80 via-transparent to-transparent"></div>
<div class="absolute top-4 left-4 right-4 flex items-center justify-between">
<div class="backdrop-blur-md bg-espresso-dark/70 text-on-primary px-3 py-1.5 rounded-full flex items-center gap-2 shadow-lg"><span class="material-symbols-outlined text-golden-honey text-base">verified</span><span class="text-xs font-bold">Specialty Grade &gt;84 SCA</span></div>
<div class="backdrop-blur-md bg-surface/90 text-espresso-dark px-3 py-1 rounded-full text-xs font-bold shadow">100% Arabica</div>
</div>
<div class="absolute bottom-4 left-4 right-4 backdrop-blur-md bg-surface-container-lowest/90 rounded-xl p-3 shadow-lg">
<div class="flex items-center justify-between">
<div class="flex items-center gap-2.5"><span class="material-symbols-outlined text-primary text-2xl">local_fire_department</span><div><div class="text-xs font-bold text-espresso-dark">Freshly Roasted</div><div class="text-[10px] text-on-surface-variant">Disangrai mingguan - Siap seduh optimal</div></div></div>
<span class="px-2 py-1 bg-surface-container text-primary font-bold text-[10px] rounded">Resting Ready</span>
</div>
</div>
</div>
</div>
<div class="absolute -top-10 -right-10 w-48 h-48 bg-golden-honey/20 rounded-full blur-3xl -z-10 pointer-events-none"></div>
<div class="absolute -bottom-10 -left-10 w-48 h-48 bg-primary/20 rounded-full blur-3xl -z-10 pointer-events-none"></div>
</div>
</div>
</div>
</section>

<!-- ROAST SPECTRUM SELECTOR -->
<section class="w-full py-12 bg-surface-container-low">
<div class="max-w-max-width mx-auto px-4 md:px-8">
<div class="bg-surface-container-lowest rounded-2xl p-6 md:p-8 shadow-md">
<div class="flex flex-col md:flex-row md:items-end justify-between gap-4 mb-6">
<div><span class="text-xs text-golden-honey uppercase tracking-widest font-bold">Spektrum Rasa & Derajat Sangrai</span><h2 class="text-xl md:text-2xl text-espresso-dark font-extrabold mt-1">Pilih Karakter Seduhan Anda</h2></div>
<p class="text-sm text-on-surface-variant max-w-md">Setiap profil sangrai mengeluarkan senyawa aromatik spesifik dari terroir tanah nusantara.</p>
</div>
<div class="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
<div class="roast-tile cursor-pointer group bg-surface-container-low hover:bg-surface-container rounded-xl p-4 transition-all duration-300" data-roast-filter="light">
<div class="flex items-center justify-between mb-3"><span class="text-sm font-bold text-espresso-dark group-hover:text-primary transition-colors">Light Roast</span><span class="px-2 py-0.5 rounded-full bg-golden-honey/20 text-secondary text-xs font-bold">High Acidity</span></div>
<div class="h-1.5 w-full bg-surface-container rounded-full overflow-hidden mb-3"><div class="h-full bg-golden-honey w-1/3 rounded-full"></div></div>
<p class="text-xs text-on-surface-variant mb-3">Dominan rasa buah segar, bunga melati, dan madu lembut. Cocok untuk V60, Kalita.</p>
<div class="flex flex-wrap gap-1"><span class="text-[10px] font-semibold bg-surface-container-lowest px-2 py-1 rounded text-espresso-dark">Citrus Floral</span><span class="text-[10px] font-semibold bg-surface-container-lowest px-2 py-1 rounded text-espresso-dark">Tea-like Body</span></div>
</div>
<div class="roast-tile cursor-pointer group bg-surface-container rounded-xl p-4 shadow-sm transition-all duration-300" data-roast-filter="medium">
<div class="flex items-center justify-between mb-3"><span class="text-sm font-bold text-primary">Medium Roast</span><span class="px-2 py-0.5 rounded-full bg-primary-container text-on-primary text-xs font-bold">Most Popular</span></div>
<div class="h-1.5 w-full bg-surface-container-high rounded-full overflow-hidden mb-3"><div class="h-full bg-primary-container w-2/3 rounded-full"></div></div>
<p class="text-xs text-on-surface-variant mb-3">Keseimbangan manis karamel, cokelat susu, asam buah matang. Ideal untuk Aeropress & French Press.</p>
<div class="flex flex-wrap gap-1"><span class="text-[10px] font-semibold bg-surface-container-lowest px-2 py-1 rounded text-espresso-dark">Brown Sugar</span><span class="text-[10px] font-semibold bg-surface-container-lowest px-2 py-1 rounded text-espresso-dark">Roasted Nutty</span></div>
</div>
<div class="roast-tile cursor-pointer group bg-surface-container-low hover:bg-surface-container rounded-xl p-4 transition-all duration-300" data-roast-filter="dark">
<div class="flex items-center justify-between mb-3"><span class="text-sm font-bold text-espresso-dark group-hover:text-primary transition-colors">Dark Roast</span><span class="px-2 py-0.5 rounded-full bg-espresso-mid/20 text-espresso-dark text-xs font-bold">Bold & Crema</span></div>
<div class="h-1.5 w-full bg-surface-container rounded-full overflow-hidden mb-3"><div class="h-full bg-espresso-dark w-full rounded-full"></div></div>
<p class="text-xs text-on-surface-variant mb-3">Kental berbobot dengan cokelat pahit pekat, rempah hangat. Sempurna untuk Espresso & Kopi Susu.</p>
<div class="flex flex-wrap gap-1"><span class="text-[10px] font-semibold bg-surface-container-lowest px-2 py-1 rounded text-espresso-dark">Dark Cacao</span><span class="text-[10px] font-semibold bg-surface-container-lowest px-2 py-1 rounded text-espresso-dark">Heavy Crema</span></div>
</div>
</div>
<div class="flex items-center gap-2 overflow-x-auto pb-1" id="catalog-category-tabs">
<button class="filter-btn active whitespace-nowrap px-4 py-2 rounded-full text-xs font-bold bg-primary text-on-primary transition-colors shadow-sm" data-category="all">Semua Pilihan</button>
<button class="filter-btn whitespace-nowrap px-4 py-2 rounded-full text-xs font-bold bg-surface-container hover:bg-surface-container-high text-espresso-dark transition-colors" data-category="single-origin">Single Origin Nusantara</button>
<button class="filter-btn whitespace-nowrap px-4 py-2 rounded-full text-xs font-bold bg-surface-container hover:bg-surface-container-high text-espresso-dark transition-colors" data-category="house-blend">House Blend</button>
<button class="filter-btn whitespace-nowrap px-4 py-2 rounded-full text-xs font-bold bg-surface-container hover:bg-surface-container-high text-espresso-dark transition-colors" data-category="filter-roast">Filter Roast (V60)</button>
<button class="filter-btn whitespace-nowrap px-4 py-2 rounded-full text-xs font-bold bg-surface-container hover:bg-surface-container-high text-espresso-dark transition-colors" data-category="espresso-roast">Espresso & Kopi Susu</button>
</div>
</div>
</div>
</section>

<!-- FEATURED PRODUCTS PREVIEW -->
<section class="w-full py-16 md:py-20 bg-surface" id="katalog-kopi">
<div class="max-w-max-width mx-auto px-4 md:px-8">
<div class="flex flex-col sm:flex-row sm:items-end justify-between gap-2 mb-12">
<div><span class="text-xs text-primary font-bold uppercase tracking-widest">Katalog Segar Roastery</span><h2 class="text-2xl md:text-3xl text-espresso-dark font-extrabold tracking-tight mt-1">Biji Kopi Specialty Kurasi</h2></div>
<div class="text-on-surface-variant text-sm flex items-center gap-1"><span class="material-symbols-outlined text-primary text-lg">schedule</span><span>Dipanggang mingguan dalam batch kecil</span></div>
</div>
<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6" id="productsPreview">
<div class="col-12 text-center py-8"><span class="material-symbols-outlined text-primary text-3xl animate-spin">progress_activity</span><p class="text-sm text-on-surface-variant mt-2">Memuat produk terbaik kami...</p></div>
</div>
<div class="text-center mt-8"><a href="__P__products.html" class="inline-flex items-center gap-2 bg-primary-container hover:bg-roast-deep text-on-primary font-bold text-sm px-6 py-3 rounded-lg shadow-md transition-all duration-300">Lihat Semua Produk <span class="material-symbols-outlined text-lg">arrow_forward</span></a></div>
</div>
</section>

<!-- SPECIALTY PILLARS -->
<section class="w-full py-16 bg-surface-container-low">
<div class="max-w-max-width mx-auto px-4 md:px-8">
<div class="text-center max-w-2xl mx-auto mb-12"><span class="text-xs text-golden-honey uppercase tracking-widest font-bold">Integritas Seduhan</span><h2 class="text-2xl md:text-3xl text-espresso-dark font-extrabold mt-1">Mengapa Memilih Biji Kopi KoMa?</h2></div>
<div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
<div class="bg-surface-container-lowest rounded-2xl p-6 shadow-sm hover:shadow-md transition-all duration-300"><div class="w-12 h-12 rounded-xl bg-surface-container flex items-center justify-center text-primary mb-4"><span class="material-symbols-outlined text-2xl">local_fire_department</span></div><h3 class="text-sm font-bold text-espresso-dark mb-2">Roasting Segar Mingguan</h3><p class="text-xs text-on-surface-variant">Disangrai batch mikro dengan mesin drum presisi agar rasa konsisten.</p></div>
<div class="bg-surface-container-lowest rounded-2xl p-6 shadow-sm hover:shadow-md transition-all duration-300"><div class="w-12 h-12 rounded-xl bg-surface-container flex items-center justify-center text-processing-leaf mb-4"><span class="material-symbols-outlined text-2xl">handshake</span></div><h3 class="text-sm font-bold text-espresso-dark mb-2">Direct Trade Petani Lokal</h3><p class="text-xs text-on-surface-variant">Kemitraan langsung dengan kelompok tani di 6 pulau nusantara.</p></div>
<div class="bg-surface-container-lowest rounded-2xl p-6 shadow-sm hover:shadow-md transition-all duration-300"><div class="w-12 h-12 rounded-xl bg-surface-container flex items-center justify-center text-golden-honey mb-4"><span class="material-symbols-outlined text-2xl">tune</span></div><h3 class="text-sm font-bold text-espresso-dark mb-2">Kustomisasi Giling Gratis</h3><p class="text-xs text-on-surface-variant">Bebas pilih biji utuh atau digiling sesuai alat seduh favorit Anda.</p></div>
<div class="bg-surface-container-lowest rounded-2xl p-6 shadow-sm hover:shadow-md transition-all duration-300"><div class="w-12 h-12 rounded-xl bg-surface-container flex items-center justify-center text-roast-amber mb-4"><span class="material-symbols-outlined text-2xl">shield</span></div><h3 class="text-sm font-bold text-espresso-dark mb-2">One-Way Degas Packaging</h3><p class="text-xs text-on-surface-variant">Kemasan zipper foil dengan katup degassing menjaga aroma hingga 6 bulan.</p></div>
</div>
</div>
</section>

<!-- TESTIMONIALS -->
<section class="w-full py-16 bg-surface-container-low">
<div class="max-w-max-width mx-auto px-4 md:px-8">
<div class="flex flex-col md:flex-row md:items-end justify-between gap-2 mb-12">
<div><span class="text-xs text-golden-honey uppercase tracking-widest font-bold">Suara Penikmat Seduh</span><h2 class="text-2xl md:text-3xl text-espresso-dark font-extrabold mt-1">Ulasan Komunitas KoMa</h2></div>
<div class="flex items-center gap-2"><div class="flex text-golden-honey"><span class="material-symbols-outlined text-lg" style="font-variation-settings:'FILL'1">star</span><span class="material-symbols-outlined text-lg" style="font-variation-settings:'FILL'1">star</span><span class="material-symbols-outlined text-lg" style="font-variation-settings:'FILL'1">star</span><span class="material-symbols-outlined text-lg" style="font-variation-settings:'FILL'1">star</span><span class="material-symbols-outlined text-lg" style="font-variation-settings:'FILL'1">star</span></div><span class="text-sm text-espresso-dark font-bold">4.9 / 5.0</span></div>
</div>
<div class="grid grid-cols-1 md:grid-cols-3 gap-6">
<div class="bg-surface-container-lowest p-6 rounded-2xl shadow-sm"><div class="flex text-golden-honey mb-3"><span class="material-symbols-outlined text-base" style="font-variation-settings:'FILL'1">star</span><span class="material-symbols-outlined text-base" style="font-variation-settings:'FILL'1">star</span><span class="material-symbols-outlined text-base" style="font-variation-settings:'FILL'1">star</span><span class="material-symbols-outlined text-base" style="font-variation-settings:'FILL'1">star</span><span class="material-symbols-outlined text-base" style="font-variation-settings:'FILL'1">star</span></div><p class="text-sm text-espresso-dark italic mb-4">"Gayo Anaerobic Natural-nya juara! Diseduh pakai V60 aroma apel merah dan madunya semerbak."</p><div class="flex items-center gap-3 pt-3 border-t border-latte-crema"><div class="w-9 h-9 rounded-full bg-primary-fixed flex items-center justify-center text-espresso-dark text-xs font-bold">DP</div><div><div class="text-xs font-bold text-espresso-dark">Dimas Pratama</div><div class="text-[10px] text-on-surface-variant">Home Brewer, Bandung</div></div></div></div>
<div class="bg-surface-container-lowest p-6 rounded-2xl shadow-sm"><div class="flex text-golden-honey mb-3"><span class="material-symbols-outlined text-base" style="font-variation-settings:'FILL'1">star</span><span class="material-symbols-outlined text-base" style="font-variation-settings:'FILL'1">star</span><span class="material-symbols-outlined text-base" style="font-variation-settings:'FILL'1">star</span><span class="material-symbols-outlined text-base" style="font-variation-settings:'FILL'1">star</span><span class="material-symbols-outlined text-base" style="font-variation-settings:'FILL'1">star</span></div><p class="text-sm text-espresso-dark italic mb-4">"Signature Espresso Blend jadi andalan coffee shop saya. Crema tebal, manis dark chocolate stabil."</p><div class="flex items-center gap-3 pt-3 border-t border-latte-crema"><div class="w-9 h-9 rounded-full bg-secondary-fixed flex items-center justify-center text-espresso-dark text-xs font-bold">SA</div><div><div class="text-xs font-bold text-espresso-dark">Sarah Amalia</div><div class="text-[10px] text-on-surface-variant">Coffee Shop Owner, Jakarta</div></div></div></div>
<div class="bg-surface-container-lowest p-6 rounded-2xl shadow-sm"><div class="flex text-golden-honey mb-3"><span class="material-symbols-outlined text-base" style="font-variation-settings:'FILL'1">star</span><span class="material-symbols-outlined text-base" style="font-variation-settings:'FILL'1">star</span><span class="material-symbols-outlined text-base" style="font-variation-settings:'FILL'1">star</span><span class="material-symbols-outlined text-base" style="font-variation-settings:'FILL'1">star</span><span class="material-symbols-outlined text-base" style="font-variation-settings:'FILL'1">star</span></div><p class="text-sm text-espresso-dark italic mb-4">"Gilingan gratisnya rapi. Kalibrasi untuk Aeropress pas, ekstrasi manisnya maksimal."</p><div class="flex items-center gap-3 pt-3 border-t border-latte-crema"><div class="w-9 h-9 rounded-full bg-surface-container-highest flex items-center justify-center text-espresso-dark text-xs font-bold">BH</div><div><div class="text-xs font-bold text-espresso-dark">Bambang Haryanto</div><div class="text-[10px] text-on-surface-variant">Manual Brew, Surabaya</div></div></div></div>
</div>
</div>
</section>
</main>
{FOOTER}
<script src="__P__assets/js/config.js"></script>
<script src="__P__assets/js/api.js"></script>
<script src="__P__assets/js/auth.js"></script>
<script src="__P__assets/js/index-app.js"></script>
<script>
(function() {{
  var toast = document.getElementById('cart-toast');
  var toastTitle = document.getElementById('toast-title');
  var toastDesc = document.getElementById('toast-desc');
  var toastTimeout;
  function showToast(product, price) {{
    if (!toast) return;
    clearTimeout(toastTimeout);
    toastTitle.textContent = product + ' Ditambahkan!';
    toastDesc.textContent = 'Rp ' + Number(price).toLocaleString('id-ID') + ' telah masuk keranjang.';
    toast.classList.remove('translate-y-20', 'opacity-0');
    toast.classList.add('translate-y-0', 'opacity-100');
    toastTimeout = setTimeout(function() {{
      toast.classList.add('translate-y-20', 'opacity-0');
      toast.classList.remove('translate-y-0', 'opacity-100');
    }}, 3000);
  }}
  document.querySelectorAll('.add-to-cart-btn').forEach(function(btn) {{
    btn.addEventListener('click', function(e) {{
      e.preventDefault();
      var product = this.getAttribute('data-product') || 'Biji Kopi';
      var price = this.getAttribute('data-price') || '98000';
      this.classList.add('scale-95');
      setTimeout(function() {{ btn.classList.remove('scale-95'); }}, 150);
      showToast(product, price);
    }});
  }});
  var roastTiles = document.querySelectorAll('.roast-tile');
  var beanCards = document.querySelectorAll('.bean-card');
  roastTiles.forEach(function(tile) {{
    tile.addEventListener('click', function() {{
      roastTiles.forEach(function(t) {{ t.classList.remove('bg-surface-container','shadow-sm'); t.classList.add('bg-surface-container-low'); }});
      this.classList.remove('bg-surface-container-low');
      this.classList.add('bg-surface-container','shadow-sm');
      var roast = this.getAttribute('data-roast-filter');
      beanCards.forEach(function(card) {{
        card.style.display = (roast === 'all' || card.getAttribute('data-roast') === roast) ? 'flex' : 'none';
      }});
    }});
  }});
  var categoryTabs = document.querySelectorAll('#catalog-category-tabs .filter-btn');
  categoryTabs.forEach(function(tab) {{
    tab.addEventListener('click', function() {{
      categoryTabs.forEach(function(t) {{ t.classList.remove('bg-primary','text-on-primary','shadow-sm'); t.classList.add('bg-surface-container','text-espresso-dark'); }});
      this.classList.remove('bg-surface-container','text-espresso-dark');
      this.classList.add('bg-primary','text-on-primary','shadow-sm');
      var category = this.getAttribute('data-category');
      beanCards.forEach(function(card) {{
        var cats = card.getAttribute('data-category') || '';
        card.style.display = (category === 'all' || cats.includes(category)) ? 'flex' : 'none';
      }});
    }});
  }});
}})();
</script>
</body></html>'''

write_file('index.html', INDEX)

# ============================================================
# PRODUCTS.HTML
# ============================================================
PRODUCTS = head("Katalog Biji Kopi - KoMa Specialty Coffee") + f'''
<body class="bg-background font-body-md text-on-surface antialiased">
{NAVBAR}
<main>
<!-- PAGE HEADER -->
<section class="w-full bg-surface-container-low py-12 px-4 md:px-8 relative overflow-hidden">
<div class="absolute -right-24 -top-24 w-96 h-96 rounded-full bg-golden-honey/10 blur-3xl pointer-events-none"></div>
<div class="max-w-max-width mx-auto flex flex-col md:flex-row md:items-end justify-between gap-6 relative z-10">
<div class="max-w-2xl">
<div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-surface-container-high text-primary text-xs uppercase tracking-widest mb-3 font-bold"><span class="material-symbols-outlined text-sm text-golden-honey" style="font-variation-settings:'FILL'1">eco</span>Kurasi Batch Sangrai Minggu Ini</div>
<h1 class="text-2xl md:text-3xl text-espresso-dark font-extrabold tracking-tight">Koleksi Biji Kopi Specialty Nusantara</h1>
<p class="text-sm text-on-surface-variant mt-2">100% Single Origin dipanggang segar setiap minggu dengan transparansi skor SCA dan catatan rasa otentik.</p>
</div>
<div class="flex items-center gap-3 overflow-x-auto pb-1">
<div class="flex items-center gap-3 bg-surface-container-lowest px-4 py-2 rounded-xl shadow-sm min-w-max"><div class="w-8 h-8 rounded-lg bg-surface-container flex items-center justify-center text-primary"><span class="material-symbols-outlined text-base">verified</span></div><div><span class="block text-[10px] text-on-surface-variant uppercase">Rata-rata Skor SCA</span><span class="text-sm text-espresso-dark font-bold">86.75 / 100</span></div></div>
<div class="flex items-center gap-3 bg-surface-container-lowest px-4 py-2 rounded-xl shadow-sm min-w-max"><div class="w-8 h-8 rounded-lg bg-surface-container flex items-center justify-center text-processing-leaf"><span class="material-symbols-outlined text-base">psychiatry</span></div><div><span class="block text-[10px] text-on-surface-variant uppercase">Jaminan Sangrai</span><span class="text-sm text-espresso-dark font-bold">&lt; 7 Hari</span></div></div>
</div>
</div>
</section>

<!-- SEARCH & FILTERS -->
<section class="w-full bg-white border-b border-outline-variant/30 py-6 px-4 md:px-8">
<div class="max-w-max-width mx-auto">
<div class="flex flex-col md:flex-row items-start md:items-end gap-4">
<div class="flex-1 w-full md:w-auto">
<label class="block text-xs font-bold uppercase tracking-wider text-on-surface-variant mb-1.5">Cari Produk</label>
<div class="relative"><input id="searchInput" type="text" class="w-full bg-surface-container-low rounded-lg pl-10 pr-3 py-2.5 text-sm text-espresso-dark focus:outline-none focus:ring-2 focus:ring-roast-caramel/30 transition-all" placeholder="Cari nama, daerah, jenis..."/><span class="material-symbols-outlined absolute left-3 top-3 text-on-surface-variant text-lg">search</span></div>
</div>
<div class="w-full md:w-auto">
<label class="block text-xs font-bold uppercase tracking-wider text-on-surface-variant mb-1.5">Urutkan</label>
<select id="sortSelect" class="w-full md:w-48 bg-surface-container-low rounded-lg px-3 py-2.5 text-sm text-espresso-dark focus:outline-none focus:ring-2 focus:ring-roast-caramel/30 cursor-pointer font-bold">
<option value="default">Pilih Urutan</option>
<option value="price-low">Harga Terendah</option>
<option value="price-high">Harga Tertinggi</option>
<option value="name-asc">A-Z Nama</option>
<option value="name-desc">Z-A Nama</option>
</select>
</div>
<div class="w-full md:w-auto">
<label class="block text-xs font-bold uppercase tracking-wider text-on-surface-variant mb-1.5">Stok</label>
<select id="stockFilter" class="w-full md:w-36 bg-surface-container-low rounded-lg px-3 py-2.5 text-sm text-espresso-dark focus:outline-none focus:ring-2 focus:ring-roast-caramel/30 cursor-pointer font-bold"><option value="all">Semua</option><option value="available">Tersedia</option></select>
</div>
<button id="resetFiltersBtn" class="px-4 py-2.5 rounded-lg bg-primary-container hover:bg-roast-deep text-on-primary font-bold text-sm transition-all flex items-center gap-1"><span class="material-symbols-outlined text-base">refresh</span>Reset Filter</button>
</div>
<p class="mt-3 text-sm text-on-surface-variant">Menampilkan <strong id="resultCount" class="text-espresso-dark">0</strong> produk</p>
</div>
</section>

<!-- PRODUCTS GRID -->
<section class="w-full py-12 px-4 md:px-8">
<div class="max-w-max-width mx-auto">
<div id="productsGrid" class="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-6">
<div class="col-12 text-center py-12"><span class="material-symbols-outlined text-primary text-4xl animate-spin">progress_activity</span><p class="text-sm text-on-surface-variant mt-2">Memuat produk terbaik kami...</p></div>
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
<script src="__P__assets/js/auth.js"></script>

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
<div class="flex items-center gap-2"><span class="material-symbols-outlined text-primary text-2xl" style="font-variation-settings:'FILL'1">local_shipping</span><div><h1 class="text-lg font-bold text-on-surface">Keranjang Belanja Kopi Anda <span class="font-normal text-on-surface-variant text-sm" id="cartHeaderCountLabel">(0 Item)</span></h1><p class="text-xs text-on-surface-variant mt-0.5">Gratis Ongkir untuk pesanan di atas Rp 250.000</p></div></div>
<div class="shrink-0 flex items-center gap-2 bg-surface-container px-3 py-1.5 rounded-lg"><span class="material-symbols-outlined text-golden-honey text-base">verified</span><span class="text-xs uppercase tracking-wide text-on-surface font-bold">Roast to Order Guarantee</span></div>
</div>
<div class="mt-2"><div class="flex justify-between items-center text-xs text-on-surface-variant mb-1"><span>Terkumpul: Rp <span id="shippingProgress">0</span></span><span class="text-primary font-bold">Target: Rp 250.000</span></div><div class="w-full bg-latte-crema h-2 rounded-full overflow-hidden"><div class="bg-primary h-full rounded-full transition-all duration-500 ease-out" id="shippingBar" style="width:0%"></div></div></div>
</div>
</section>

<!-- Main Content -->
<section class="w-full max-w-max-width mx-auto px-4 md:px-8 py-4 pb-16">
<div class="grid grid-cols-1 lg:grid-cols-12 gap-6 lg:gap-8 items-start">
<!-- Left: Cart Items -->
<div class="lg:col-span-7 xl:col-span-8 space-y-4">
<div class="flex items-center justify-between px-1"><span class="text-xs tracking-wider uppercase text-on-surface-variant font-bold">Daftar Biji Kopi & Peralatan</span><button class="text-on-surface-variant hover:text-error transition-colors text-xs flex items-center gap-1" id="clearCartBtn" type="button"><span class="material-symbols-outlined text-sm">delete_sweep</span><span>Kosongkan Keranjang</span></button></div>
<div id="cartItemsList" class="space-y-4">
<!-- Cart items rendered by JS -->
</div>
<div id="emptyCartState" class="bg-surface-container-lowest rounded-xl p-8 text-center shadow-sm">
<span class="material-symbols-outlined text-4xl text-outline-variant">shopping_bag</span>
<p class="text-sm text-on-surface-variant mt-2 mb-4">Keranjang Anda masih kosong. Mulai jelajahi biji kopi specialty kami!</p>
<a href="__P__products.html" class="inline-flex items-center gap-2 bg-primary text-on-primary font-bold text-sm px-6 py-3 rounded-lg hover:bg-roast-deep transition-colors"><span class="material-symbols-outlined text-lg">shopping_cart</span>Jelajahi Produk</a>
</div>
</div>
<!-- Right: Order Summary -->
<aside class="lg:col-span-5 xl:col-span-4 space-y-4 sticky top-20">
<div class="bg-surface-container-lowest rounded-xl p-6 shadow-md">
<h2 class="text-lg font-bold text-on-surface mb-4">Ringkasan Pesanan</h2>
<div class="mb-4 pb-4 bg-surface-container-low/60 p-3 rounded-lg">
<label class="text-xs uppercase tracking-wider text-on-surface-variant font-bold block mb-1.5">Voucher / Diskon Member</label>
<div class="flex gap-2"><input type="text" class="flex-1 bg-surface-container-lowest uppercase tracking-wider text-xs px-3 py-2 rounded-md text-on-surface font-bold focus:outline-none" placeholder="KODE VOUCHER" id="voucherInput"/><button class="bg-primary hover:bg-roast-deep text-on-primary text-xs px-3.5 py-2 rounded-md transition-colors font-bold" id="applyVoucherBtn">Terapkan</button></div>
<p class="text-[10px] text-on-surface-variant mt-1" id="voucherMsg"></p>
</div>
<div class="space-y-2.5 text-sm text-on-surface">
<div class="flex justify-between"><span class="text-on-surface-variant">Subtotal Produk</span><span class="font-semibold" id="cartSubtotal">Rp 0</span></div>
<div class="flex justify-between text-primary hidden" id="discountRow"><span class="flex items-center gap-1"><span>Diskon Kupon</span></span><span class="font-bold" id="discountAmount">-Rp 0</span></div>
<div class="flex justify-between"><span class="text-on-surface-variant">Estimasi Ongkir</span><span class="text-processing-leaf font-bold" id="shippingCost">Rp 15.000</span></div>
</div>
<div class="mt-4 pt-4 bg-surface-container-low -mx-6 px-6 py-3 flex justify-between items-baseline">
<div><span class="text-xs uppercase tracking-wider text-on-surface-variant block">Total Pembayaran</span></div>
<span class="text-xl font-extrabold text-primary" id="cartTotal">Rp 0</span>
</div>
<form id="checkoutForm" class="mt-4 space-y-3"><label class="block text-xs font-semibold" for="shippingAddress">Alamat pengiriman</label><textarea id="shippingAddress" required class="w-full rounded-lg border p-3" rows="2"></textarea><label class="block text-xs font-semibold" for="paymentMethod">Metode pembayaran</label><select id="paymentMethod" class="w-full rounded-lg border p-3"><option>Bank Transfer</option><option>QRIS</option><option>Cash on Delivery</option></select><p id="cartMessage" role="status"></p><button type="submit" class="w-full bg-primary text-on-primary py-3 rounded-lg font-bold">Proses Checkout</button></form>
<div class="mt-4 pt-2 text-center"><span class="text-[10px] font-bold uppercase tracking-widest text-outline block mb-2">Metode Pembayaran</span><div class="flex items-center justify-center flex-wrap gap-1.5 text-[10px] text-on-surface font-bold"><span class="px-2 py-1 bg-surface-container rounded">QRIS</span><span class="px-2 py-1 bg-surface-container rounded">GoPay</span><span class="px-2 py-1 bg-surface-container rounded">OVO</span><span class="px-2 py-1 bg-surface-container rounded">BCA VA</span></div></div>
</div>
</aside>
</div>
</section>
</main>
{FOOTER}
<script src="__P__assets/js/config.js"></script>
<script src="__P__assets/js/api.js"></script>
<script src="__P__assets/js/auth.js"></script>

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
<label class="block text-sm font-semibold text-espresso-mid" for="identifier">Email atau Nomor WhatsApp</label>
<div class="relative"><span class="material-symbols-outlined absolute left-3 top-3.5 text-outline pointer-events-none">local_cafe</span><input autocomplete="username" spellcheck="false" class="w-full bg-surface-container-low focus:bg-surface-container-lowest text-on-surface text-sm pl-11 pr-4 py-3 rounded-xl outline-none transition-all placeholder:text-outline/60 focus:shadow-md focus:shadow-roast-caramel/10" id="identifier" placeholder="nama@email.com atau 0812xxxx" required type="text"/></div>
</div>
<div class="space-y-1">
<div class="flex items-center justify-between"><label class="block text-sm font-semibold text-espresso-mid" for="password">Kata Sandi</label><a class="text-xs text-primary hover:text-roast-deep underline underline-offset-4 transition-colors" href="#">Lupa Kata Sandi?</a></div>
<div class="relative"><span class="material-symbols-outlined absolute left-3 top-3.5 text-outline pointer-events-none">lock</span><input autocomplete="current-password" class="w-full bg-surface-container-low focus:bg-surface-container-lowest text-on-surface text-sm pl-11 pr-12 py-3 rounded-xl outline-none transition-all placeholder:text-outline/60 focus:shadow-md focus:shadow-roast-caramel/10" id="password" placeholder="••••••••" required type="password"/><button class="absolute right-3 top-3 text-outline hover:text-espresso-dark transition-colors" id="togglePasswordBtn" onclick="var p=document.getElementById('password');var i=document.getElementById('pwdEyeIcon');p.type=p.type==='password'?'text':'password';i.textContent=p.type==='password'?'visibility':'visibility_off'" type="button"><span class="material-symbols-outlined text-[20px]" id="pwdEyeIcon">visibility</span></button></div>
</div>
<div class="flex items-center gap-2 pt-1"><input class="w-4 h-4 rounded text-roast-caramel accent-primary cursor-pointer" id="rememberMe" type="checkbox"/><span class="text-sm text-on-surface-variant font-medium">Ingat saya di perangkat ini</span></div>
<button class="w-full bg-primary hover:bg-roast-deep text-on-primary font-bold text-sm py-3.5 px-4 rounded-xl transition-all shadow-md shadow-primary/25 hover:shadow-lg flex items-center justify-center gap-2" type="submit"><span id="btnLabel">Masuk ke Akun KoMa</span><span class="material-symbols-outlined text-lg">arrow_forward</span></button>
</form>
</div>
<div class="mt-8 pt-4 flex flex-wrap items-center justify-center gap-1.5 text-center"><span class="text-sm text-on-surface-variant">Belum memiliki akun KoMa?</span><a class="text-sm text-primary hover:text-roast-deep font-semibold underline underline-offset-4 transition-colors" href="__P__register.html">Daftar sebagai Member Komunitas</a></div>
</div>
<!-- Right: Member Benefits -->
<div class="lg:col-span-5 flex flex-col justify-between rounded-2xl overflow-hidden bg-espresso-dark text-inverse-on-surface relative shadow-xl shadow-espresso-dark/15">
<div class="absolute inset-0 bg-cover bg-center opacity-30 mix-blend-luminosity" style="background-image:url('__P__assets/img/coffe_trees.jpeg')"></div>
<div class="absolute inset-0 bg-gradient-to-t from-espresso-dark via-espresso-dark/80 to-espresso-dark/40"></div>
<div class="relative z-10 p-6 sm:p-8 flex flex-col h-full justify-between">
<div>
<div class="flex items-center justify-between gap-2 mb-6"><span class="inline-flex items-center gap-1.5 px-2 py-1 rounded-full bg-golden-honey/20 text-golden-honey text-xs font-semibold tracking-wider uppercase"><span class="material-symbols-outlined text-[14px]">stars</span>Keistimewaan Eksklusif</span></div>
<h2 class="text-lg md:text-xl text-surface-container-lowest font-extrabold leading-tight mb-2">Keistimewaan Member KoMa</h2>
<p class="text-xs text-latte-crema/80 mb-6 leading-relaxed">Bergabung bersama kurator rasa dan barista profesional dari Aceh Gayo hingga Pegunungan Bintang Papua.</p>
<div class="space-y-3">
<div class="flex items-start gap-3 p-3 rounded-xl bg-surface-container-lowest/10 hover:bg-surface-container-lowest/15 transition-all"><div class="p-2 rounded-lg bg-roast-amber/30 text-golden-honey flex items-center justify-center shrink-0"><span class="material-symbols-outlined text-[20px]">percent</span></div><div><h3 class="text-sm font-semibold text-surface-container-lowest">Diskon 10% Batch Sangrai</h3><p class="text-[11px] text-latte-crema/75">Alokasi istimewa setiap jadwal sangrai awal bulan.</p></div></div>
<div class="flex items-start gap-3 p-3 rounded-xl bg-surface-container-lowest/10 hover:bg-surface-container-lowest/15 transition-all"><div class="p-2 rounded-lg bg-processing-leaf/30 text-tertiary-fixed flex items-center justify-center shrink-0"><span class="material-symbols-outlined text-[20px]">tune</span></div><div><h3 class="text-sm font-semibold text-surface-container-lowest">Free Grind Customization</h3><p class="text-[11px] text-latte-crema/75">Pilihan gilingan presisi dari Whole Bean hingga Espresso.</p></div></div>
<div class="flex items-start gap-3 p-3 rounded-xl bg-surface-container-lowest/10 hover:bg-surface-container-lowest/15 transition-all"><div class="p-2 rounded-lg bg-golden-honey/30 text-golden-honey flex items-center justify-center shrink-0"><span class="material-symbols-outlined text-[20px]">table_bar</span></div><div><h3 class="text-sm font-semibold text-surface-container-lowest">Akses Tasting Table</h3><p class="text-[11px] text-latte-crema/75">Sesi cupping privat bulanan bersama Q-Grader KoMa.</p></div></div>
</div>
</div>
<div class="mt-6 pt-4 bg-espresso-mid/80 rounded-xl p-3 flex items-center justify-between">
<div class="flex items-center gap-2"><div class="w-8 h-8 rounded-lg bg-roast-caramel/30 flex items-center justify-center text-golden-honey"><span class="material-symbols-outlined text-sm">verified</span></div><div><p class="text-xs text-surface-container-lowest font-bold">100% Direct-Trade Origin</p><p class="text-[10px] text-latte-crema/70">Transparansi rantai pasok kopi Nusantara</p></div></div>
<div class="flex items-center gap-1"><span class="w-2 h-2 rounded-full bg-golden-honey"></span><span class="w-2 h-2 rounded-full bg-golden-honey"></span><span class="w-2 h-2 rounded-full bg-golden-honey"></span><span class="w-2 h-2 rounded-full bg-golden-honey/40"></span><span class="w-2 h-2 rounded-full bg-golden-honey/20"></span></div>
</div>
</div>
</div>
</div>
</div>
</main>
<script src="__P__assets/js/config.js"></script><script src="__P__assets/js/api.js"></script><script src="__P__assets/js/auth.js"></script>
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
<div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-surface-container-high text-roast-deep text-xs mb-3"><span class="material-symbols-outlined text-[14px]" style="font-variation-settings:'FILL'1">stars</span><span class="uppercase tracking-wider font-bold">Akses Eksklusif Kurasi Nusantara</span></div>
<h1 class="text-2xl md:text-3xl text-espresso-dark font-extrabold tracking-tight mb-2">Bergabung dengan Komunitas Penikmat Kopi KoMa</h1>
<p class="text-sm text-on-surface-variant">Dapatkan akses prioritas panen micro-lot Nusantara dan panduan seduh personal.</p>
</div>
<div class="bg-surface-container-lowest rounded-xl p-6 md:p-8 shadow-sm">
<form class="space-y-4" id="komaRegisterForm" >
<div><label class="block text-sm font-semibold text-espresso-mid mb-1" for="reg-fullname">Nama Lengkap</label><div class="relative"><span class="material-symbols-outlined absolute left-3 top-3 text-outline text-[18px]">person</span><input class="w-full pl-10 pr-4 py-2.5 rounded-lg bg-latte-foam text-espresso-dark text-sm placeholder-outline-variant focus:outline-none focus:bg-surface-container-lowest focus:ring-2 focus:ring-roast-caramel/30 transition-all" id="reg-fullname" placeholder="Contoh: Rian Pratama" required type="text"/></div></div>
<div><label class="block text-sm font-semibold text-espresso-mid mb-1" for="reg-email">Alamat Email Aktif</label><div class="relative"><span class="material-symbols-outlined absolute left-3 top-3 text-outline text-[18px]">mail</span><input autocomplete="email" spellcheck="false" class="w-full pl-10 pr-4 py-2.5 rounded-lg bg-latte-foam text-espresso-dark text-sm placeholder-outline-variant focus:outline-none focus:bg-surface-container-lowest focus:ring-2 focus:ring-roast-caramel/30 transition-all" id="reg-email" placeholder="rian.pratama@koma.id" required type="email"/></div></div>
<div><label class="block text-sm font-semibold text-espresso-mid mb-1" for="reg-phone">Nomor WhatsApp</label><div class="relative"><span class="material-symbols-outlined absolute left-3 top-3 text-outline text-[18px]">chat</span><input class="w-full pl-10 pr-4 py-2.5 rounded-lg bg-latte-foam text-espresso-dark text-sm placeholder-outline-variant focus:outline-none focus:bg-surface-container-lowest focus:ring-2 focus:ring-roast-caramel/30 transition-all" id="reg-phone" placeholder="0812 3456 7890" required type="tel"/></div></div>
<div class="grid grid-cols-1 md:grid-cols-2 gap-4">
<div><label class="block text-sm font-semibold text-espresso-mid mb-1" for="reg-password">Kata Sandi</label><div class="relative"><span class="material-symbols-outlined absolute left-3 top-3 text-outline text-[18px]">lock</span><input autocomplete="new-password" class="w-full pl-10 pr-4 py-2.5 rounded-lg bg-latte-foam text-espresso-dark text-sm placeholder-outline-variant focus:outline-none focus:bg-surface-container-lowest focus:ring-2 focus:ring-roast-caramel/30 transition-all" id="reg-password" placeholder="Min. 8 karakter" required type="password"/></div></div>
<div><label class="block text-sm font-semibold text-espresso-mid mb-1" for="reg-confirm">Konfirmasi Kata Sandi</label><div class="relative"><span class="material-symbols-outlined absolute left-3 top-3 text-outline text-[18px]">lock_reset</span><input autocomplete="new-password" class="w-full pl-10 pr-4 py-2.5 rounded-lg bg-latte-foam text-espresso-dark text-sm placeholder-outline-variant focus:outline-none focus:bg-surface-container-lowest focus:ring-2 focus:ring-roast-caramel/30 transition-all" id="reg-confirm" placeholder="Ulangi kata sandi" required type="password"/></div></div>
</div>
<label class="flex items-start gap-2 cursor-pointer"><input class="mt-1 w-4 h-4 rounded text-roast-caramel accent-primary cursor-pointer" required type="checkbox"/><span class="text-sm text-on-surface-variant">Saya menyetujui <a class="text-primary font-semibold underline" href="#">Syarat & Ketentuan</a> dan Kebijakan Privasi KoMa.</span></label>
<button class="w-full py-3 px-4 rounded-lg bg-roast-caramel text-on-primary font-bold text-sm shadow-md hover:bg-roast-deep transition-all duration-200 flex items-center justify-center gap-2" type="submit"><span>Buat Akun Member KoMa</span><span class="material-symbols-outlined text-[16px]">arrow_forward</span></button>
<div class="pt-2 flex flex-col items-center gap-2 text-center">
<div class="inline-flex items-center gap-1.5 text-processing-leaf text-xs bg-latte-foam px-3 py-1 rounded-full"><span class="material-symbols-outlined text-[14px]" style="font-variation-settings:'FILL'1">verified_user</span><span>100% Data Anda Aman</span></div>
<p class="text-sm text-on-surface-variant mt-1">Sudah punya akun? <a class="text-primary font-semibold hover:text-roast-deep underline underline-offset-4" href="__P__login.html">Masuk di sini</a></p>
</div>
</form>
</div>
</div>
<!-- Right: Benefits -->
<div class="lg:col-span-5 flex flex-col space-y-4 lg:pt-2">
<div class="relative rounded-xl overflow-hidden shadow-md bg-surface-container-high">
<img class="w-full h-56 object-cover" src="__P__assets/img/story.jpg" alt="KoMa Coffee" onerror="this.style.display='none'"/>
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
<script src="__P__assets/js/config.js"></script><script src="__P__assets/js/api.js"></script><script src="__P__assets/js/auth.js"></script>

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
<div class="space-y-1"><div class="flex items-center gap-2 text-roast-amber"><span class="material-symbols-outlined text-sm" style="font-variation-settings:'FILL'1">person</span><span class="text-xs uppercase tracking-wider font-bold">Member Portal</span></div><h1 class="text-xl text-espresso-dark font-extrabold tracking-tight">Dashboard Pelanggan</h1><p class="text-sm text-on-surface-variant">Selamat datang kembali! Kelola pesanan dan profil Anda.</p></div>
<button class="inline-flex items-center gap-2 px-4 py-2 rounded-lg bg-surface-container-lowest text-espresso-dark text-sm font-bold shadow-sm hover:bg-surface-container transition-all"><span class="material-symbols-outlined text-base">receipt_long</span>Lihat Riwayat Pesanan</button>
</div>
<!-- KPI Cards -->
<div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
<div class="bg-surface-container-lowest p-4 rounded-xl shadow-sm hover:-translate-y-1 transition-transform"><div class="flex items-center justify-between mb-3"><span class="text-xs uppercase tracking-wider font-bold text-on-surface-variant">Total Pesanan</span><div class="w-8 h-8 rounded-lg bg-surface-container-high text-primary flex items-center justify-center"><span class="material-symbols-outlined text-base">shopping_bag</span></div></div><div class="text-xl font-extrabold text-espresso-dark" id="stat-total-orders">12</div><div class="text-xs text-processing-leaf font-bold mt-1">3 pesanan aktif</div></div>
<div class="bg-surface-container-lowest p-4 rounded-xl shadow-sm hover:-translate-y-1 transition-transform"><div class="flex items-center justify-between mb-3"><span class="text-xs uppercase tracking-wider font-bold text-on-surface-variant">Total Pengeluaran</span><div class="w-8 h-8 rounded-lg bg-surface-container-high text-secondary flex items-center justify-center"><span class="material-symbols-outlined text-base">payments</span></div></div><div class="text-xl font-extrabold text-espresso-dark" id="stat-total-spent">Rp 1.250.000</div><div class="text-xs text-on-surface-variant mt-1">Selama menjadi member</div></div>
<div class="bg-surface-container-lowest p-4 rounded-xl shadow-sm hover:-translate-y-1 transition-transform"><div class="flex items-center justify-between mb-3"><span class="text-xs uppercase tracking-wider font-bold text-on-surface-variant">Poin Loyalitas</span><div class="w-8 h-8 rounded-lg bg-surface-container-high text-golden-honey flex items-center justify-center"><span class="material-symbols-outlined text-base">star</span></div></div><div class="text-xl font-extrabold text-espresso-dark">2.850</div><div class="text-xs text-golden-honey font-bold mt-1">Tier: Gold Member</div></div>
<div class="bg-surface-container-lowest p-4 rounded-xl shadow-sm hover:-translate-y-1 transition-transform"><div class="flex items-center justify-between mb-3"><span class="text-xs uppercase tracking-wider font-bold text-on-surface-variant">Favorit</span><div class="w-8 h-8 rounded-lg bg-surface-container-high text-roast-caramel flex items-center justify-center"><span class="material-symbols-outlined text-base">favorite</span></div></div><div class="text-xl font-extrabold text-espresso-dark">5</div><div class="text-xs text-on-surface-variant mt-1">Biji kopi tersimpan</div></div>
</div>
<!-- Recent Orders -->
<div class="bg-surface-container-lowest rounded-xl p-6 shadow-sm">
<div class="flex items-center justify-between mb-4 pb-3"><div><div class="text-xs uppercase font-bold text-roast-amber tracking-wider">Riwayat Terbaru</div><h2 class="text-lg font-bold text-espresso-dark">Pesanan Saya</h2></div></div>
<div class="overflow-x-auto">
<table class="w-full text-sm text-left"><thead><tr class="bg-surface-container-low text-on-surface-variant text-xs uppercase tracking-wider"><th class="py-3 px-3 rounded-l-lg">ID Pesanan</th><th class="py-3 px-3">Produk</th><th class="py-3 px-3">Tanggal</th><th class="py-3 px-3">Total</th><th class="py-3 px-3 rounded-r-lg">Status</th></tr></thead>
<tbody class="divide-y divide-surface-container-low" id="recent-orders-body">
<tr class="hover:bg-surface-container-low/50"><td class="py-3 px-3 font-bold text-primary">#KM-8841</td><td class="py-3 px-3">Aceh Gayo Anaerobic (200g)</td><td class="py-3 px-3 text-on-surface-variant">24 Okt 2023</td><td class="py-3 px-3 font-bold text-espresso-dark">Rp 98.000</td><td class="py-3 px-3"><span class="inline-flex items-center gap-1 px-2 py-0.5 rounded-full bg-secondary-container/50 text-on-secondary-container text-xs font-bold"><span class="w-1.5 h-1.5 rounded-full bg-roast-amber"></span>Menunggu Sangrai</span></td></tr>
<tr class="hover:bg-surface-container-low/50"><td class="py-3 px-3 font-bold text-primary">#KM-8839</td><td class="py-3 px-3">Kamojang Lactic (200g)</td><td class="py-3 px-3 text-on-surface-variant">22 Okt 2023</td><td class="py-3 px-3 font-bold text-espresso-dark">Rp 125.000</td><td class="py-3 px-3"><span class="inline-flex items-center gap-1 px-2 py-0.5 rounded-full bg-processing-leaf/20 text-tertiary text-xs font-bold"><span class="w-1.5 h-1.5 rounded-full bg-processing-leaf"></span>Dikirim</span></td></tr>
<tr class="hover:bg-surface-container-low/50 opacity-75"><td class="py-3 px-3 font-bold text-on-surface-variant">#KM-8835</td><td class="py-3 px-3">Flores Bajawa (500g)</td><td class="py-3 px-3 text-on-surface-variant">18 Okt 2023</td><td class="py-3 px-3 font-bold text-espresso-dark">Rp 145.000</td><td class="py-3 px-3"><span class="inline-flex items-center gap-1 px-2 py-0.5 rounded-full bg-surface-container text-on-surface-variant text-xs font-bold">Selesai</span></td></tr>
</tbody></table>
</div>
</div>
</main>
{FOOTER}
<script src="__P__assets/js/config.js"></script><script src="__P__assets/js/api.js"></script><script src="__P__assets/js/auth.js"></script>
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
<div class="space-y-1"><div class="flex items-center gap-2 text-roast-amber"><span class="material-symbols-outlined text-sm" style="font-variation-settings:'FILL'1">tune</span><span class="text-xs uppercase tracking-wider font-bold">Roastery Operations & Control Hub</span></div><h1 class="text-xl text-espresso-dark font-extrabold tracking-tight">KoMa Roastery Management & Batch Control</h1><div class="flex items-center gap-2 text-sm text-on-surface-variant"><span class="material-symbols-outlined text-base">calendar_today</span><span id="current-date">Loading...</span></div></div>
<div class="flex flex-wrap items-center gap-2"><button class="inline-flex items-center gap-1.5 px-4 py-2 rounded-lg bg-surface-container-lowest text-espresso-dark text-sm font-bold shadow-sm hover:bg-surface-container transition-all"><span class="material-symbols-outlined text-base">download</span>Ekspor CSV</button><button class="inline-flex items-center gap-1.5 px-4 py-2 rounded-lg bg-espresso-dark text-on-primary text-sm font-bold shadow-md hover:bg-espresso-mid transition-all"><span class="material-symbols-outlined text-base">print</span>Cetak Laporan</button></div>
</div>
<!-- Live Machine Status -->
<div class="relative overflow-hidden bg-espresso-dark text-latte-foam rounded-xl p-4 md:p-6 shadow-xl">
<div class="absolute -right-10 -bottom-10 w-48 h-48 rounded-full bg-roast-caramel/10 blur-2xl pointer-events-none"></div>
<div class="relative z-10 flex flex-col lg:flex-row lg:items-center justify-between gap-4">
<div class="flex items-center gap-3"><div class="relative flex items-center justify-center w-10 h-10 rounded-xl bg-surface-container-highest/20 text-roast-amber shrink-0"><span class="material-symbols-outlined text-xl animate-pulse">local_fire_department</span><span class="absolute top-1 right-1 w-2 h-2 rounded-full bg-processing-leaf ring-2 ring-espresso-dark"></span></div><div><div class="flex items-center gap-2"><span class="text-sm font-bold text-latte-foam">Mesin Drum Micro-Roaster</span><span class="bg-processing-leaf/20 text-tertiary-fixed px-2 py-0.5 rounded-full text-xs font-bold">READY</span></div><p class="text-xs text-outline-variant">Drum Stabil - Gas 2.4 kPa - Exhaust 85%</p></div></div>
<div class="flex flex-wrap items-center gap-6"><div><div class="text-[10px] uppercase tracking-wider text-outline-variant">Drum Temp</div><div class="text-lg font-bold text-golden-honey">195.4 C</div></div><div><div class="text-[10px] uppercase tracking-wider text-outline-variant">Env Temp</div><div class="text-lg font-bold text-latte-foam">162.0 C</div></div><button class="bg-roast-caramel hover:bg-roast-deep text-on-primary px-4 py-2 rounded-lg text-xs font-bold flex items-center gap-1.5 shadow-md transition-all"><span class="material-symbols-outlined text-sm">monitor_heart</span>Live Scope</button></div>
</div>
</div>
<!-- KPI Cards -->
<div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
<div class="bg-surface-container-lowest p-4 rounded-xl shadow-sm hover:-translate-y-1 transition-transform"><div class="flex items-center justify-between mb-3"><span class="text-xs uppercase tracking-wider font-bold text-on-surface-variant">Omset Bulan Ini</span><div class="w-8 h-8 rounded-lg bg-surface-container-high text-primary flex items-center justify-center"><span class="material-symbols-outlined text-base">payments</span></div></div><div class="text-lg font-extrabold text-espresso-dark" id="stat-revenue">Rp 48.650.000</div><div class="flex items-center gap-1 mt-1 text-xs text-tertiary font-bold"><span class="material-symbols-outlined text-xs">arrow_upward</span>+18.4%</div></div>
<div class="bg-surface-container-lowest p-4 rounded-xl shadow-sm hover:-translate-y-1 transition-transform"><div class="flex items-center justify-between mb-3"><span class="text-xs uppercase tracking-wider font-bold text-on-surface-variant">Biji Tersangrai</span><div class="w-8 h-8 rounded-lg bg-surface-container-high text-secondary flex items-center justify-center"><span class="material-symbols-outlined text-base">grain</span></div></div><div class="text-lg font-extrabold text-espresso-dark">142 <span class="text-sm font-normal text-on-surface-variant">Kg</span></div><div class="flex items-center gap-1 mt-1 text-xs text-roast-amber font-bold"><span class="material-symbols-outlined text-xs">task_alt</span>Batch #240 Selesai</div></div>
<div class="bg-surface-container-lowest p-4 rounded-xl shadow-sm hover:-translate-y-1 transition-transform"><div class="flex items-center justify-between mb-3"><span class="text-xs uppercase tracking-wider font-bold text-on-surface-variant">Pesanan Pending</span><div class="w-8 h-8 rounded-lg bg-surface-container-high text-roast-caramel flex items-center justify-center"><span class="material-symbols-outlined text-base">inventory_2</span></div></div><div class="text-lg font-extrabold text-espresso-dark" id="stat-pending-orders">18 <span class="text-sm font-normal text-on-surface-variant">Pesanan</span></div><div class="flex items-center gap-1 mt-1 text-xs text-primary font-bold"><span class="material-symbols-outlined text-xs">local_shipping</span>Siap kirim</div></div>
<div class="bg-surface-container-lowest p-4 rounded-xl shadow-sm hover:-translate-y-1 transition-transform"><div class="flex items-center justify-between mb-3"><span class="text-xs uppercase tracking-wider font-bold text-on-surface-variant">Stok Green Beans</span><div class="w-8 h-8 rounded-lg bg-surface-container-high text-processing-leaf flex items-center justify-center"><span class="material-symbols-outlined text-base">warehouse</span></div></div><div class="text-lg font-extrabold text-espresso-dark">860 <span class="text-sm font-normal text-on-surface-variant">Kg</span></div><div class="flex items-center gap-1 mt-1 text-xs text-on-surface-variant"><span class="material-symbols-outlined text-xs text-processing-leaf">check_circle</span>Climate Controlled</div></div>
</div>
<!-- Orders Table -->
<div class="bg-surface-container-lowest rounded-xl p-6 shadow-sm">
<div class="flex flex-col md:flex-row md:items-center justify-between gap-3 mb-4 pb-3"><div><div class="text-xs uppercase font-bold text-roast-amber tracking-wider">Antrian Pesanan</div><h2 class="text-lg font-bold text-espresso-dark">Manajemen Pesanan Terbaru</h2></div></div>
<div class="overflow-x-auto">
<table class="w-full text-sm text-left"><thead><tr class="bg-surface-container-low text-on-surface-variant text-xs uppercase tracking-wider"><th class="py-3 px-3 rounded-l-lg">ID</th><th class="py-3 px-3">Pembeli</th><th class="py-3 px-3">Produk</th><th class="py-3 px-3">Total</th><th class="py-3 px-3 rounded-r-lg">Status</th></tr></thead>
<tbody class="divide-y divide-surface-container-low" id="admin-orders-body">
<tr class="hover:bg-surface-container-low/50"><td class="py-3 px-3 font-bold text-primary">#KM-8841</td><td class="py-3 px-3">Bima Aditya</td><td class="py-3 px-3">Aceh Gayo Anaerobic (250g)</td><td class="py-3 px-3 font-bold text-espresso-dark">Rp 145.000</td><td class="py-3 px-3"><span class="inline-flex items-center gap-1 px-2 py-0.5 rounded-full bg-secondary-container/50 text-on-secondary-container text-xs font-bold">Menunggu Sangrai</span></td></tr>
<tr class="hover:bg-surface-container-low/50"><td class="py-3 px-3 font-bold text-primary">#KM-8840</td><td class="py-3 px-3">Kopi Titik Temu</td><td class="py-3 px-3">Flores Bajawa (3 Kg)</td><td class="py-3 px-3 font-bold text-espresso-dark">Rp 840.000</td><td class="py-3 px-3"><span class="inline-flex items-center gap-1 px-2 py-0.5 rounded-full bg-processing-leaf/20 text-tertiary text-xs font-bold">Siap Kirim</span></td></tr>
<tr class="hover:bg-surface-container-low/50"><td class="py-3 px-3 font-bold text-primary">#KM-8839</td><td class="py-3 px-3">Sarah Nadira</td><td class="py-3 px-3">Kamojang Lactic (200g)</td><td class="py-3 px-3 font-bold text-espresso-dark">Rp 175.000</td><td class="py-3 px-3"><span class="inline-flex items-center gap-1 px-2 py-0.5 rounded-full bg-processing-leaf/20 text-tertiary text-xs font-bold">Siap Kirim</span></td></tr>
<tr class="hover:bg-surface-container-low/50 opacity-75"><td class="py-3 px-3 font-bold text-on-surface-variant">#KM-8838</td><td class="py-3 px-3">Reza Pratama</td><td class="py-3 px-3">Toraja Sapan (500g)</td><td class="py-3 px-3 font-bold text-espresso-dark">Rp 210.000</td><td class="py-3 px-3"><span class="inline-flex items-center gap-1 px-2 py-0.5 rounded-full bg-surface-container text-on-surface-variant text-xs font-bold">Selesai</span></td></tr>
</tbody></table>
</div>
</div>
</main>
{FOOTER}
<script src="__P__assets/js/config.js"></script><script src="__P__assets/js/api.js"></script><script src="__P__assets/js/auth.js"></script>
<script src="__P__assets/js/dashboard-admin.js"></script>
<script>
var now=new Date();var d=document.getElementById('current-date');if(d){{var days=['Minggu','Senin','Selasa','Rabu','Kamis','Jumat','Sabit'];var months=['Januari','Februari','Maret','April','Mei','Juni','Juli','Agustus','September','Oktober','November','Desember'];d.textContent=days[now.getDay()]+', '+now.getDate()+' '+months[now.getMonth()]+' '+now.getFullYear();}}
</script>
</body></html>'''

write_file('pages/dashboard-admin.html', DASH_ADMIN)

print("\nAll files generated successfully!")
