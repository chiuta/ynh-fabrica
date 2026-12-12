import re
import unittest
from pathlib import Path

from tools import build_site
from tools.site_strings import KEYS, LANGS, T

ROOT = Path(__file__).resolve().parent.parent


class Site(unittest.TestCase):
    def test_27_languages_complete(self):
        self.assertEqual(len(LANGS), 27)
        self.assertEqual(set(LANGS), set(T))
        for c, t in T.items():
            self.assertEqual(set(t), set(KEYS), c)
            for k, v in t.items():
                self.assertTrue(v.strip(), f"{c}.{k} gol")

    def test_yiddish_is_rtl(self):
        self.assertEqual(LANGS["yi"][1], "rtl")

    def test_generated_files_are_current(self):
        # fișierele comise trebuie să corespundă generatorului (rulează build_site.py după orice modificare)
        for c in LANGS:
            self.assertEqual(build_site.readme_path(c).read_text(encoding="utf-8"), build_site.render_readme(c), c)
        self.assertEqual((ROOT / "docs" / "index.html").read_text(encoding="utf-8"), build_site.render_page())

    def test_readme_links_resolve_and_bar_has_all(self):
        for c in LANGS:
            p = build_site.readme_path(c)
            text = p.read_text(encoding="utf-8")
            bar = text.splitlines()[2]
            self.assertEqual(bar.count(" · "), 26, c)
            for target in re.findall(r"\]\(([^)#]+)\)", text):
                if target.startswith("http"):
                    continue
                self.assertTrue((p.parent / target).resolve().exists(), f"{p}: {target}")

    def test_title_first_then_bar(self):
        for c in LANGS:
            lines = build_site.readme_path(c).read_text(encoding="utf-8").splitlines()
            self.assertEqual(lines[0], "# ynh-fabrica")
            self.assertTrue(lines[2].startswith(("[", "**")))

    def test_only_buymeacoffee_support(self):
        for c in LANGS:
            t = build_site.readme_path(c).read_text(encoding="utf-8").lower()
            self.assertIn("buymeacoffee.com/echo.of.the.strings", t)
            self.assertNotIn("patreon", t)
            self.assertNotIn("cnred", t)

    def test_page_has_no_external_scripts(self):
        h = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")
        self.assertNotIn("<script src", h)
        self.assertIn("Content-Security-Policy", h)


if __name__ == "__main__":
    unittest.main()
