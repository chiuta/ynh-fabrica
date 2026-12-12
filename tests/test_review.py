import unittest

from tests import helpers
import common
import review


def q(**kw):
    d = {"name": "X", "status": "needs-review", "upstream": "https://example.org/a/b", "license": None,
         "reason": "r", "attempts": 0}
    d.update(kw)
    return d


class ReviewTest(unittest.TestCase):
    def test_approve_unsupported_host_needs_archetype_and_license(self):
        helpers.temp_queue({"a": q()})
        with self.assertRaises(SystemExit):
            review.main(["approve", "a", "--license", "MIT"])          # fără arhetip, gazdă fără API
        with self.assertRaises(SystemExit):
            review.main(["approve", "a", "--archetype", "static"])     # fără licență
        review.main(["approve", "a", "--license", "BUSL-1.1", "--archetype", "static"])
        e = common.load_queue()["a"]
        self.assertEqual((e["status"], e["license"], e["archetype"], e["complexity"], e["manual"]),
                         ("pending", "BUSL-1.1", "static", 1, True))
        self.assertNotIn("reason", e)

    def test_reject_and_retry(self):
        helpers.temp_queue({"a": q(), "b": q(status="failed", attempts=2)})
        review.main(["reject", "a", "--note", "nu e self-hostable"])
        e = common.load_queue()["a"]
        self.assertEqual(e["status"], "rejected")
        self.assertIn("nu e self-hostable", e["reason"])
        review.main(["retry", "b"])
        self.assertEqual((common.load_queue()["b"]["status"], common.load_queue()["b"]["attempts"]), ("pending", 0))

    def test_invalid_input_rejected(self):
        helpers.temp_queue({"a": q()})
        for args in (["approve", "zzz"], ["approve", "a", "--license", "MIT; rm -rf /", "--archetype", "static"],
                     ["approve", "a", "--license", "MIT", "--archetype", "nonsense"], ["retry", "a"]):
            with self.assertRaises(SystemExit):
                review.main(args)


if __name__ == "__main__":
    unittest.main()
