"""
test_lista.py - Pruebas básicas de la Tarea 3 (estaEnRango y estaEnLista).
Autor: Jorge Peña Sobrado (CETI - PPS)
Ejecutar:  python -m unittest discover -s tests -v
"""
import unittest

from src.lista.lista import estaEnRango, estaEnLista, LISTA_EJEMPLO


class TestLista(unittest.TestCase):
    def test_esta_en_rango(self):
        # (valor, minimo, maximo, esperado)
        casos = [(5, 1, 20, True), (1, 1, 20, True), (20, 1, 20, True),
                 (0, 1, 20, False), (21, 1, 20, False), (2.5, 1, 3, True),
                 (5, 20, 1, False)]                      # rango invertido
        for valor, minimo, maximo, esperado in casos:
            with self.subTest(valor=valor, minimo=minimo, maximo=maximo):
                self.assertEqual(estaEnRango(valor, minimo, maximo), esperado)
        with self.assertRaises(TypeError):
            estaEnRango("5", 1, 20)

    def test_esta_en_lista(self):
        self.assertTrue(estaEnLista(14, LISTA_EJEMPLO))
        self.assertFalse(estaEnLista(8, LISTA_EJEMPLO))
        with self.assertRaises(TypeError):
            estaEnLista(1, "123")


if __name__ == "__main__":
    unittest.main()
