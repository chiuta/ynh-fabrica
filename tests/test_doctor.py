import unittest

from tools import doctor


class T(unittest.TestCase):
    def test_missing(self):
        self.assertEqual(doctor.missing(["A"], ("A", "B")), ["B"])
        self.assertEqual(doctor.missing([], ("A",)), ["A"])
        self.assertEqual(doctor.missing(["A", "B"], ("A", "B")), [])


if __name__ == "__main__":
    unittest.main()
