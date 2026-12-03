import unittest
from src.validaciones.funciones import estaEnRango, estaEnLista


class TestLista(unittest.TestCase):
    def test_esta_en_rango(self):
        self.assertTrue(estaEnRango(1, 1, 20))
        self.assertTrue(estaEnRango(20, 1, 20))
        self.assertTrue(estaEnRango(10, 1, 20))
        self.assertFalse(estaEnRango(0, 1, 20))
        self.assertFalse(estaEnRango(21, 1, 20))

    def test_esta_en_lista(self):
        datos = [6, 14, 11, 3, 2, 1, 15, 19]
        self.assertTrue(estaEnLista(6, datos))
        self.assertTrue(estaEnLista(19, datos))
        self.assertFalse(estaEnLista(7, datos))
        self.assertFalse(estaEnLista(1, []))


if __name__ == "__main__":
    unittest.main()
