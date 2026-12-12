import unittest

from tests import helpers  # noqa: F401
import forge


class ForgeTest(unittest.TestCase):
    def test_parse_known_hosts_without_network(self):
        r = forge.parse("https://codeberg.org/blenderdumbass/BDServer/src/branch/main")
        self.assertEqual((r.kind, r.path), ("gitea", "blenderdumbass/BDServer"))
        r = forge.parse("https://salsa.debian.org/blade/apt-cacher-ng/-/tree/debian/sid")
        self.assertEqual((r.kind, r.path), ("gitlab", "blade/apt-cacher-ng"))
        r = forge.parse("https://github.com/apache/airflow/")
        self.assertEqual((r.kind, r.path), ("github", "apache/airflow"))
        self.assertIsNone(forge.parse("ftp://example.org/a/b"))
        self.assertIsNone(forge.parse(""))

    def test_license_text_heuristic(self):
        f = forge.spdx_from_text
        self.assertEqual(f("GNU AFFERO GENERAL PUBLIC LICENSE Version 3"), "AGPL-3.0")
        self.assertEqual(f("GNU GENERAL PUBLIC LICENSE Version 2, June 1991"), "GPL-2.0")
        self.assertEqual(f("MIT License. Permission is hereby granted, free of charge"), "MIT")
        self.assertEqual(f("Apache License Version 2.0, January 2004"), "Apache-2.0")
        self.assertIsNone(f("Commons Clause + something custom"))

    def test_token_not_sent_to_other_hosts(self):
        import os
        os.environ["GITHUB_TOKEN"] = "secret"
        try:
            self.assertIn("Authorization", forge._headers("https://api.github.com/repos/a/b"))
            self.assertNotIn("Authorization", forge._headers("https://gitlab.com/api/v4/x"))
            self.assertNotIn("Authorization", forge._headers("https://evil.example/api.github.com"))
        finally:
            del os.environ["GITHUB_TOKEN"]


if __name__ == "__main__":
    unittest.main()
