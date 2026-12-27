"""Test de flux complet al build_one.sh cu `claude`, package_linter și package_check SIMULATE.
Rulează într-o copie temporară a depozitului (WORK este fix lângă script), cu DRY_RUN=1."""
import json
import os
import shutil
import stat
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = '''packaging_format = 2
id = "demo"
name = "Demo"
version = "1.0~ynh1"
description.en = "d"
[upstream]
license = "MIT"
[integration]
yunohost = ">= 12.0"
[resources]
[resources.apt]
packages = "nginx"
'''
FAKE_CLAUDE = '''#!/usr/bin/env bash
# simulează `claude -p`: scrie manifestul (dacă lipsește) și raportează un cost
[ -f manifest.toml ] || cat > manifest.toml <<'M'
%s
M
echo '{"total_cost_usd": 0.25}'
''' % MANIFEST
LINTER = '#!/usr/bin/env python3\nimport json,sys\nprint(json.dumps({"success":[],"info":[],"warning":[],"error":%s,"critical":["AppCatalog.is_in_catalog"]}) if "--json" in sys.argv else "ok")\n'
# primul apel dă nivel 2, următoarele nivel 4 (simulează o reparare reușită)
CHECK = '''#!/usr/bin/env bash
n=$(cat .calls 2>/dev/null || echo 0); n=$((n+1)); echo $n > .calls
if [ -n "$FAKE_LEVELS" ]; then lvl=$(echo $FAKE_LEVELS | cut -d, -f$n); [ -n "$lvl" ] || lvl=$(echo $FAKE_LEVELS | awk -F, '{print $NF}'); fi
echo "{\\"level\\": $lvl}" > results_0.json
'''


def make_exec(p, text):
    p.write_text(text)
    p.chmod(p.stat().st_mode | stat.S_IEXEC)


class Pipeline(unittest.TestCase):
    def run_build(self, levels, linter_errors="[]", claude=FAKE_CLAUDE, extra=None):
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, True)
        repo = tmp / "r"
        shutil.copytree(ROOT, repo, ignore=shutil.ignore_patterns("work", "results", ".git", "__pycache__"))
        w = repo / "work"
        (w / "package_linter").mkdir(parents=True)
        make_exec(w / "package_linter" / "package_linter.py", LINTER % linter_errors)
        (w / "package_check").mkdir()
        make_exec(w / "package_check" / "package_check.sh", CHECK)
        (w / "venv" / "bin").mkdir(parents=True)
        (w / "venv" / "bin" / "python").symlink_to(shutil.which("python3"))
        bindir = tmp / "bin"
        bindir.mkdir()
        make_exec(bindir / "claude", claude)
        env = {**os.environ, "PATH": f"{bindir}:{os.environ['PATH']}", "DRY_RUN": "1", "FAKE_LEVELS": levels,
               "APP_ID": "demo", "APP_NAME": "Demo", "APP_UPSTREAM": "https://example.org/demo",
               "APP_LICENSE": "MIT", "APP_DESCRIPTION": "d", "ARCHETYPE": "static", **(extra or {})}
        self.repo = repo
        p = subprocess.run(["bash", str(repo / "tools" / "build_one.sh")], env=env, capture_output=True, text=True)
        f = repo / "results" / "result-demo.json"
        return p, json.loads(f.read_text()) if f.exists() else None

    def test_pass_first_time(self):
        _, r = self.run_build("4")
        self.assertEqual((r["status"], r["level"]), ("passed", "4"))
        self.assertAlmostEqual(r["cost_usd"], 0.25)

    def test_repair_then_pass(self):
        p, r = self.run_build("2,4")
        self.assertEqual((r["status"], r["level"]), ("passed", "4"))
        self.assertIn("reparare 1/2", p.stdout)
        self.assertAlmostEqual(r["cost_usd"], 0.5)

    def test_fails_after_max_repairs(self):
        _, r = self.run_build("2")
        self.assertEqual(r["status"], "failed")
        self.assertAlmostEqual(r["cost_usd"], 0.75)

    def test_linter_error_blocks(self):
        _, r = self.run_build("4", linter_errors='["Manifest.bad"]')
        self.assertEqual(r["status"], "failed")

    def test_bad_key_is_infra(self):
        p, r = self.run_build("4", claude='#!/usr/bin/env bash\necho "Invalid API key" >&2\nexit 1\n')
        self.assertEqual((r["status"], p.returncode), ("infra", 1))
        self.assertIn("Invalid API key", r["detail"])

    def test_no_publish_in_generate_step(self):
        self.run_build("4", extra={"DRY_RUN": "0"})
        ready = json.loads((self.repo / "results" / "ready-demo.json").read_text())
        self.assertEqual(ready["status"], "ready")
        self.assertTrue((self.repo / "results" / "pkg-demo" / "manifest.toml").is_file())


if __name__ == "__main__":
    unittest.main()
