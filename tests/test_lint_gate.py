import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

from tests import helpers


def stub_linter(report, plain="plain report"):
    d = pathlib.Path(tempfile.mkdtemp())
    f = d / "package_linter.py"
    f.write_text("import sys, json\n"
                 f"R = {json.dumps(report)!r}\n"
                 f"P = {plain!r}\n"
                 "print(R if '--json' in sys.argv else P)\n")
    return f


def gate(report):
    f = stub_linter(report)
    return subprocess.run([sys.executable, str(helpers.ROOT / "tools" / "lint_gate.py"), str(f), str(f.parent)],
                          capture_output=True, text=True)


class LintGateTest(unittest.TestCase):
    def test_only_catalog_errors_pass(self):
        r = gate({"success": [], "info": [], "warning": ["Manifest.license"],
                  "error": ["AppCatalog.state_is_working"], "critical": ["AppCatalog.is_in_catalog"]})
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn("LINT_GATE: ok", r.stdout)

    def test_other_errors_block(self):
        r = gate({"success": [], "info": [], "warning": [], "error": ["AppCatalog.state_is_working", "Manifest.license"],
                  "critical": []})
        self.assertEqual(r.returncode, 1)
        self.assertIn("Manifest.license", r.stdout)

    def test_other_critical_blocks(self):
        r = gate({"success": [], "info": [], "warning": [], "error": [], "critical": ["App.mandatory_scripts"]})
        self.assertEqual(r.returncode, 1)

    def test_invalid_output(self):
        f = pathlib.Path(tempfile.mkdtemp()) / "l.py"
        f.write_text("print('not json')\n")
        r = subprocess.run([sys.executable, str(helpers.ROOT / "tools" / "lint_gate.py"), str(f), "."],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 2)


if __name__ == "__main__":
    unittest.main()
