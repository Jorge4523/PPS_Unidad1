import unittest
from src.conversor.funciones import esBinario, binarioADecimal


class TestBinario(unittest.TestCase):
    def test_binarios_validos(self):
        self.assertTrue(esBinario("1001"))
        self.assertTrue(esBinario("0"))
        self.assertTrue(esBinario("1"))
        self.assertEqual(binarioADecimal("1001"), 9)

    def test_binarios_invalidos(self):
        self.assertFalse(esBinario("Hola"))
        self.assertFalse(esBinario("10201"))
        self.assertFalse(esBinario(""))
        self.assertFalse(esBinario(None))
        with self.assertRaises(ValueError):
            binarioADecimal("Hola")


if __name__ == "__main__":
    unittest.main()
