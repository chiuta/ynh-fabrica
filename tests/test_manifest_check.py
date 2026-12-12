import tempfile
import unittest
from pathlib import Path

from tools import manifest_check

GOOD = '''packaging_format = 2
id = "x"
name = "X"
version = "1.0~ynh1"
description.en = "d"
[upstream]
license = "MIT"
[integration]
yunohost = ">= 12.0"
[resources]
[resources.sources.main]
url = "https://e.org/a.tar.gz"
sha256 = "%s"
[resources.apt]
packages = "nginx"
'''
SHA = "3f1a9c0d8b2e4f6a7c5d1e0b9a8f7e6d5c4b3a291807f6e5d4c3b2a1908f7e6d"


def run(text):
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "manifest.toml").write_text(text)
        return manifest_check.check(Path(d))


class T(unittest.TestCase):
    def test_good(self):
        self.assertEqual(run(GOOD % SHA), [])

    def test_php_resource_rejected(self):
        self.assertTrue(any("resources.php" in e for e in run(GOOD % SHA + "[resources.php]\nversion='8'\n")))

    def test_sqlite_rejected(self):
        self.assertTrue(any("database" in e for e in run(GOOD % SHA + "[resources.database]\ntype='sqlite'\n")))

    def test_fake_sha(self):
        self.assertTrue(any("sha256" in e for e in run(GOOD % ("a" * 64))))
        self.assertTrue(any("sha256" in e for e in run(GOOD % "abc")))

    def test_missing_and_invalid(self):
        self.assertTrue(run("x = ["))
        self.assertTrue(any("packaging_format" in e for e in run('id="x"')))

    def test_guides_only_name_real_resources(self):
        bad = ("`php`", "resursa `python`")
        for g in Path("templates").rglob("*.md"):
            t = g.read_text()
            for b in bad:
                if b in t:
                    # permis doar în fraze care neagă existența resursei
                    for line in t.splitlines():
                        if b in line:
                            self.assertIn("Nu există", line, f"{g}: {line}")


if __name__ == "__main__":
    unittest.main()
