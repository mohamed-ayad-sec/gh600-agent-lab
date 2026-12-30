import unittest

from app import calculer


class TestCalculer(unittest.TestCase):
    def test_operations(self):
        self.assertEqual(calculer("add", 2, 3), 5)
        self.assertEqual(calculer("sub", 5, 3), 2)
        self.assertEqual(calculer("mul", 4, 3), 12)
        self.assertEqual(calculer("div", 9, 3), 3)

    def test_modulo(self):
        self.assertEqual(calculer("mod", 9, 4), 1)
        self.assertEqual(calculer("mod", -9, 4), 3)
        self.assertAlmostEqual(calculer("mod", 5.5, 2), 1.5)

    def test_division_par_zero(self):
        with self.assertRaises(ValueError):
            calculer("div", 1, 0)

    def test_modulo_par_zero(self):
        with self.assertRaises(ValueError):
            calculer("mod", 1, 0)

    def test_operation_inconnue(self):
        with self.assertRaises(ValueError):
            calculer("pow", 2, 3)


if __name__ == "__main__":
    unittest.main()
