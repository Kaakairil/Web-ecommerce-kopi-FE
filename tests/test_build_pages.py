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

    def test_generated_login_password_toggle_has_name_and_tap_target(self):
        page = (ROOT / "pages" / "login.html").read_text(encoding="utf-8")
        self.assertIn('aria-label="Tampilkan kata sandi"', page)
        self.assertIn('w-11 h-11', page)


if __name__ == "__main__":
    unittest.main()
