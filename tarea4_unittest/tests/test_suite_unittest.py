# -*- coding: utf-8 -*-
"""
Suite de tests unitarios con unittest para esBinario, estaEnRango y estaEnLista.
Autor: Jorge Peña Sobrado | Curso: CETI | Asignatura: PPS
"""

import unittest
from src.funciones import esBinario, estaEnRango, estaEnLista


class TestEsBinario(unittest.TestCase):
    """Pruebas unitarias para la función esBinario."""

    def test_cadenas_binarias_validas(self):
        self.assertTrue(esBinario("1001"))
        self.assertTrue(esBinario("0"))
        self.assertTrue(esBinario("1"))
        self.assertTrue(esBinario("00000000"))
        self.assertTrue(esBinario("11111111"))

    def test_cadenas_no_binarias(self):
        self.assertFalse(esBinario("Hola"))
        self.assertFalse(esBinario("10201"))
        self.assertFalse(esBinario("0b101"))
        self.assertFalse(esBinario("-101"))
        self.assertFalse(esBinario("10.01"))

    def test_comportamientos_no_deseados_entrada(self):
        self.assertFalse(esBinario(""))
        self.assertFalse(esBinario("   "))
        self.assertFalse(esBinario(" 101"))
        self.assertFalse(esBinario("101\n"))
        self.assertFalse(esBinario(None))
        self.assertFalse(esBinario(1001))
        self.assertFalse(esBinario(["1", "0"]))
        self.assertFalse(esBinario(True))


class TestEstaEnRango(unittest.TestCase):
    """Pruebas unitarias para la función estaEnRango."""

    def test_valores_dentro_de_rango(self):
        self.assertTrue(estaEnRango(10, 1, 20))
        self.assertTrue(estaEnRango(1, 1, 20))    # límite inferior
        self.assertTrue(estaEnRango(20, 1, 20))   # límite superior
        self.assertTrue(estaEnRango(0, -5, 5))    # rango con negativos
        self.assertTrue(estaEnRango(2.5, 1.0, 3.0))

    def test_valores_fuera_de_rango(self):
        self.assertFalse(estaEnRango(0, 1, 20))
        self.assertFalse(estaEnRango(21, 1, 20))
        self.assertFalse(estaEnRango(-10, -5, 5))

    def test_rango_invertido_o_degenerado(self):
        self.assertTrue(estaEnRango(5, 5, 5))
        self.assertFalse(estaEnRango(10, 20, 1))  # mínimo mayor que máximo

    def test_tipos_invalidos(self):
        with self.assertRaises(TypeError):
            estaEnRango("10", 1, 20)
        with self.assertRaises(TypeError):
            estaEnRango(None, 1, 20)
        with self.assertRaises(TypeError):
            estaEnRango(True, 0, 2)  # bool no debe colarse como int
        with self.assertRaises(TypeError):
            estaEnRango(10, "1", 20)


class TestEstaEnLista(unittest.TestCase):
    """Pruebas unitarias para la función estaEnLista."""

    def setUp(self):
        self.lista_ejemplo = [6, 14, 11, 3, 2, 1, 15, 19]

    def test_elemento_presente(self):
        self.assertTrue(estaEnLista(6, self.lista_ejemplo))
        self.assertTrue(estaEnLista(19, self.lista_ejemplo))
        self.assertTrue(estaEnLista(1, self.lista_ejemplo))

    def test_elemento_ausente(self):
        self.assertFalse(estaEnLista(7, self.lista_ejemplo))
        self.assertFalse(estaEnLista(-1, self.lista_ejemplo))
        self.assertFalse(estaEnLista(1, []))

    def test_casos_especiales_y_tipos(self):
        # En Python 1 == True, comprobamos que no se confundan
        self.assertFalse(estaEnLista(True, [1, 2, 3]))
        self.assertFalse(estaEnLista(1, [True, False]))
        self.assertTrue(estaEnLista(True, [True, False]))
        self.assertFalse(estaEnLista("6", self.lista_ejemplo))
        self.assertFalse(estaEnLista(None, self.lista_ejemplo))

    def test_lista_invalida(self):
        with self.assertRaises(TypeError):
            estaEnLista(1, None)
        with self.assertRaises(TypeError):
            estaEnLista(1, 12345)
        with self.assertRaises(TypeError):
            estaEnLista("a", "abc")


if __name__ == "__main__":
    unittest.main()
