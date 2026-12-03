"""
test_binario.py - Pruebas básicas de la Tarea 2 (esBinario).
Autor: Jorge Peña Sobrado (CETI - PPS)
Ejecutar:  python -m unittest discover -s tests -v
"""
import unittest

from src.binario.binario import esBinario, binarioADecimal


class TestBinario(unittest.TestCase):
    def test_binarios_validos(self):
        # (cadena, valor decimal esperado)
        casos = (("0", 0), ("1", 1), ("1001", 9), ("0000", 0), ("1111111", 127))
        for cadena, decimal in casos:
            with self.subTest(cadena=cadena):
                self.assertTrue(esBinario(cadena))
                self.assertEqual(binarioADecimal(cadena), decimal)

    def test_binarios_invalidos(self):
        for cadena in ("Hola", "102", "", " ", "10 01", "0b101", "1_0", "-101", "1.0", None, 1001):
            with self.subTest(cadena=cadena):
                self.assertFalse(esBinario(cadena))
        with self.assertRaises(ValueError):
            binarioADecimal("Hola")


if __name__ == "__main__":
    unittest.main()
