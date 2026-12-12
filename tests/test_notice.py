import pathlib
import subprocess
import sys
import tempfile
import unittest

from tests import helpers


class NoticeTest(unittest.TestCase):
    def run_tool(self, d, level):
        subprocess.run([sys.executable, str(helpers.ROOT / "tools" / "add_notice.py"), str(d), "Demo", level, "MIT", "https://x"],
                       check=True)

    def test_idempotent_and_updates_level(self):
        d = pathlib.Path(tempfile.mkdtemp())
        (d / "README.md").write_text("# Demo\n\nText.\n")
        self.run_tool(d, "5")
        self.run_tool(d, "6")
        t = (d / "README.md").read_text()
        self.assertEqual(t.count("ynh-fabrica-notice:start"), 1)
        self.assertIn("quality level 6", t)
        self.assertNotIn("quality level 5", t)
        self.assertTrue(t.startswith("# Demo"))


if __name__ == "__main__":
    unittest.main()
