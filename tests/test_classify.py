import unittest

from tests import helpers  # noqa: F401
from classify import classify


class ClassifyTest(unittest.TestCase):
    def check(self, exp, langs, files, assets):
        self.assertEqual(classify(langs, files, assets), exp)

    def test_static(self):
        self.check("static", {"JavaScript": 9, "HTML": 5}, ["index.html"], ["site-dist.zip"])

    def test_binary(self):
        self.check("binary", {"Go": 9}, ["go.mod", "Dockerfile"], ["app_Linux_x86_64.tar.gz", "app_darwin.zip"])

    def test_php_python_node(self):
        self.check("php", {"PHP": 9}, ["composer.json"], [])
        self.check("python", {"Python": 9}, ["requirements.txt"], [])
        self.check("node", {"TypeScript": 9}, ["package.json"], [])

    def test_source_build_docker_other(self):
        self.check("source-build", {"Rust": 9}, ["Cargo.toml"], ["app-macos.zip"])
        self.check("docker", {"Shell": 9}, ["Dockerfile"], [])
        self.check("other", {"Ruby": 9}, ["Gemfile"], [])


if __name__ == "__main__":
    unittest.main()
