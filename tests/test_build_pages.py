import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).parents[1]


class BuiltPageAccessibilityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        subprocess.run([sys.executable, "tools/build_pages.py"], cwd=ROOT, check=True)

    def test_generated_catalog_controls_have_labels_and_section_heading(self):
        page = (ROOT / "pages" / "products.html").read_text(encoding="utf-8")
        for field in ("searchInput", "sortSelect", "stockFilter"):
            self.assertIn(f'for="{field}"', page)
        self.assertIn('<h2 class="sr-only" id="productsHeading">Daftar produk</h2>', page)

    def test_generated_pages_include_page_metadata_and_semantic_footer_headings(self):
        page = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn('name="description"', page)
        self.assertIn('rel="icon"', page)
        self.assertNotIn('<h4 class="font-bold text-golden-honey', page)

    def test_login_and_register_ask_for_what_the_backend_accepts(self):
        login = (ROOT / "pages" / "login.html").read_text(encoding="utf-8")
        self.assertIn(">Email atau Nama Pengguna</label>", login)
        self.assertNotIn("0812xxxx", login)
        register = (ROOT / "pages" / "register.html").read_text(encoding="utf-8")
        self.assertIn(">Nama Pengguna</label>", register)

    def test_cart_page_starts_loading_not_empty(self):
        """The cart takes a moment to arrive; until then the page must not
        tell a buyer with items that the cart is empty."""
        page = (ROOT / "pages" / "cart.html").read_text(encoding="utf-8")
        self.assertRegex(page, r'id="emptyCartState" class="hidden ')
        self.assertRegex(page, r'id="cartItemsList"[^>]*aria-busy="true"')
        self.assertIn("Memuat keranjang", page)
        self.assertNotIn("(0 Item)", page)
        self.assertNotIn('id="cartTotal">Rp 0<', page)
        self.assertRegex(page, r'<button type="submit" disabled')

    def test_wide_cart_row_keeps_every_part_on_one_line(self):
        css = (ROOT / "assets" / "css" / "koma.css").read_text(encoding="utf-8")
        self.assertIn(".cart-row__info, .cart-row .koma-stepper, .cart-row__remove { grid-column: auto; }", css)

    def test_admin_page_has_order_actions_and_stock_section(self):
        page = (ROOT / "pages" / "dashboard-admin.html").read_text(encoding="utf-8")
        self.assertIn(">Aksi</th>", page)
        for element in ("admin-more-orders", "admin-stock-body", "stock-search"):
            self.assertIn(f'id="{element}"', page)
        self.assertIn('for="stock-search"', page)

    def test_admin_page_labels_match_the_data(self):
        page = (ROOT / "pages" / "dashboard-admin.html").read_text(encoding="utf-8")
        self.assertNotIn("Omset Bulan Ini", page)  # the figure is all-time
        self.assertIn("'Sabtu'", page)

    def test_generated_login_password_toggle_has_name_and_tap_target(self):
        page = (ROOT / "pages" / "login.html").read_text(encoding="utf-8")
        self.assertIn('aria-label="Tampilkan kata sandi"', page)
        self.assertIn('w-11 h-11', page)

    def test_simple_home_hero_has_single_primary_cta(self):
        page = (ROOT / "index.html").read_text(encoding="utf-8")
        # exactly one hero CTA targeting the product catalog
        self.assertEqual(page.count("Beli Biji Kopi Segar"), 1)

    def test_home_includes_promo_and_story_strip(self):
        page = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn("Gratis", page)
        self.assertIn("Kisah", page)

    def test_products_header_matches_simple_hero_style(self):
        page = (ROOT / "pages" / "products.html").read_text(encoding="utf-8")
        self.assertIn('<h2 class="sr-only" id="productsHeading">Daftar produk</h2>', page)
        self.assertIn('for="searchInput"', page)
        self.assertIn('href="..', page)  # hero CTA stays relative-safe

    def test_homepage_title_is_language_matched(self):
        page = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn("<title>Homepage</title>", page)

    def test_products_page_title_is_simple(self):
        page = (ROOT / "pages" / "products.html").read_text(encoding="utf-8")
        self.assertIn("<title>Produk</title>", page)

    def test_mobile_nav_panel_exists_and_is_closed_at_desktop(self):
        page = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn('id="mobile-nav"', page)
        self.assertIn('class="hidden lg:hidden', page)
        # hamburger toggle still wired
        self.assertIn("mobile-nav').classList.toggle", page)


if __name__ == "__main__":
    unittest.main()
