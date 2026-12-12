import datetime
import html
import json
import subprocess
import sys
import unittest

from tests import helpers
import common


def run_tool(name, *args, env=None):
    import os
    e = dict(os.environ, **(env or {}))
    return subprocess.run([sys.executable, str(helpers.ROOT / "tools" / name), *args],
                          capture_output=True, text=True, env=e, cwd=str(helpers.ROOT / "tools"))


def base(**kw):
    d = {"name": "X", "status": "pending", "archetype": "static", "complexity": 1, "upstream": "u",
         "license": "MIT", "added_date": 1, "attempts": 0}
    d.update(kw)
    return d


class QueueFlowTest(unittest.TestCase):
    def test_pick_orders_simple_first_and_respects_cap(self):
        d = helpers.temp_queue({
            "p": base(archetype="php", complexity=3), "s": base(), "n": base(archetype="node", complexity=5),
            "r": base(status="needs-review"), "g": base(gone=True)})
        env = {"PYTHONPATH": str(helpers.ROOT / "tools")}
        import pick_next
        sys.argv = ["pick_next.py", "5"]
        import io, contextlib
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            pick_next.main()
        ids = [a["id"] for a in json.loads(buf.getvalue())]
        self.assertEqual(ids, ["s", "p", "n"])
        month = datetime.date.today().strftime("%Y-%m")
        q = common.load_queue()
        q["s"]["last_run"] = month + "-01"
        common.save_queue(q)
        import os
        os.environ["MAX_PER_MONTH"] = "1"
        try:
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                pick_next.main()
            self.assertEqual(json.loads(buf.getvalue()), [])
        finally:
            del os.environ["MAX_PER_MONTH"]

    def test_record_results_modes(self):
        d = helpers.temp_queue({"a": base(status="passed", outdated=True, pkg_version="1~ynh1"),
                                "b": base(), "c": base()})
        res = d / "res"
        res.mkdir()
        (res / "result-a.json").write_text(json.dumps({"id": "a", "status": "passed", "detail": "ok", "mode": "update",
                                                        "level": "6", "pkg_version": "2~ynh1"}))
        (res / "result-b.json").write_text(json.dumps({"id": "b", "status": "passed", "detail": "DRY_RUN: x", "mode": "new"}))
        (res / "result-c.json").write_text(json.dumps({"id": "c", "status": "failed", "detail": "x", "mode": "new", "level": "3"}))
        import record_results
        sys.argv = ["record_results.py", str(res)]
        record_results.main()
        q = common.load_queue()
        self.assertFalse(q["a"]["outdated"])
        self.assertEqual(q["a"]["pkg_version"], "2~ynh1")
        self.assertNotIn("last_run", q["a"])          # actualizarea nu consumă plafonul
        self.assertEqual(q["b"]["status"], "pending")  # DRY_RUN nu modifică coada
        self.assertEqual((q["c"]["status"], q["c"]["attempts"]), ("failed", 1))

    def test_update_failed_keeps_package_published(self):
        d = helpers.temp_queue({"a": base(status="passed", outdated=True)})
        res = d / "res"
        res.mkdir()
        (res / "result-a.json").write_text(json.dumps({"id": "a", "status": "update-failed", "detail": "x", "mode": "update"}))
        import record_results
        sys.argv = ["record_results.py", str(res)]
        record_results.main()
        q = common.load_queue()
        self.assertEqual(q["a"]["status"], "passed")
        self.assertTrue(q["a"]["update_failed"])

    def test_catalog_escapes_html(self):
        d = helpers.temp_queue({"a": base(status="passed", name='<script>alert(1)</script>', description='"><img src=x>',
                                           level=5, repo_url="https://github.com/o/a_ynh")})
        import render_catalog
        render_catalog.ROOT = d
        render_catalog.main()
        page = (d / "docs" / "catalog" / "index.html").read_text()
        self.assertNotIn("<script>alert(1)</script>", page)
        self.assertNotIn('"><img', page)
        self.assertIn(html.escape("<script>alert(1)</script>"), page)


if __name__ == "__main__":
    unittest.main()


class BudgetTest(unittest.TestCase):
    def test_costs_recorded_even_for_dry_run_and_budget_blocks_picking(self):
        import io, contextlib, os
        d = helpers.temp_queue({"a": base(), "b": base()})
        res = d / "res"
        res.mkdir()
        (res / "result-a.json").write_text(json.dumps({"id": "a", "status": "passed", "detail": "DRY_RUN: x",
                                                        "mode": "new", "cost_usd": 1.25}))
        (res / "result-b.json").write_text(json.dumps({"id": "b", "status": "failed", "detail": "package_check: x",
                                                        "mode": "new", "cost_usd": 0.75}))
        import record_results
        sys.argv = ["record_results.py", str(res)]
        record_results.main()
        month = datetime.date.today().strftime("%Y-%m")
        self.assertAlmostEqual(common.load_spend()[month], 2.0)
        self.assertEqual(common.load_queue()["a"]["status"], "pending")      # DRY_RUN nu schimbă starea
        import pick_next
        sys.argv = ["pick_next.py", "5"]
        os.environ["MAX_MONTHLY_USD"] = "2.0"
        try:
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                pick_next.main()
            self.assertEqual(json.loads(buf.getvalue()), [])
        finally:
            del os.environ["MAX_MONTHLY_USD"]
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            pick_next.main()
        self.assertTrue(json.loads(buf.getvalue()))                          # fără plafon strâns, alege

    def test_status_shows_spend_and_failure_causes(self):
        d = helpers.temp_queue({"a": base(status="failed", detail="package_check: nivel 3 < 5"),
                                "b": base(status="failed", detail="package_check: nivel 4 < 5")})
        common.add_spend(datetime.date.today().strftime("%Y-%m"), 3.5)
        import render_status
        render_status.ROOT = d
        render_status.main()
        t = (d / "STATUS.md").read_text()
        self.assertIn("$3.50", t)
        self.assertIn("2× failed: package_check", t)
