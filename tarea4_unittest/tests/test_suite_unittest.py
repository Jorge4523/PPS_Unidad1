"""
test_suite_unittest.py - Suite de tests con unittest para las 3 funciones del
ejercicio: esBinario (Tarea 2), estaEnRango y estaEnLista (Tarea 3).
Autor: Jorge Peña Sobrado (CETI - PPS)

Estructura: los casos se declaran como listas de tuplas (entrada, esperado) y
métodos auxiliares los recorren con subTest, de modo que añadir una prueba nueva
es añadir una tupla y cada fallo se informa de forma individual.

Ejecutar:  python -m unittest discover -s tests -v
"""
import unittest

from src.binario.binario import esBinario
from src.lista.lista import estaEnRango, estaEnLista

LISTA = [6, 14, 11, 3, 2, 1, 15, 19]


class PruebasParametrizadas(unittest.TestCase):
    """Clase base con los métodos auxiliares que recorren los casos."""

    def comprobar_casos(self, funcion, casos):
        """Comprueba funcion(*entrada) == esperado para cada (entrada, esperado)."""
        for entrada, esperado in casos:
            with self.subTest(entrada=entrada):
                self.assertEqual(funcion(*entrada), esperado)

    def comprobar_excepciones(self, funcion, casos, excepcion):
        """Comprueba que funcion(*entrada) lanza la excepción indicada."""
        for entrada in casos:
            with self.subTest(entrada=entrada):
                with self.assertRaises(excepcion):
                    funcion(*entrada)


class TestEsBinario(PruebasParametrizadas):
    def test_cadenas_binarias_validas(self):
        self.comprobar_casos(esBinario, [
            (("1001",), True), (("0",), True), (("1",), True),
            (("0000",), True), (("1" * 1000,), True)])

    def test_cadenas_no_binarias(self):
        self.comprobar_casos(esBinario, [
            (("Hola",), False), (("102",), False), (("2",), False),
            (("1001a",), False), (("10 01",), False), ((" 1001",), False),
            (("1001\n",), False), (("0b101",), False), (("1_0",), False),
            (("-101",), False), (("1.0",), False)])

    def test_comportamientos_no_deseados_entrada(self):
        self.comprobar_casos(esBinario, [
            (("",), False), ((" ",), False),                         # vacías
            (("١٠١",), False), (("１０１",), False), (("²",), False),   # dígitos Unicode no ASCII
            ((None,), False), ((1001,), False), ((10.1,), False), ((True,), False),
            (([1, 0, 1],), False), (((1, 0),), False), (({"1": 0},), False), ((b"101",), False)])


class TestEstaEnRango(PruebasParametrizadas):
    def test_valores_dentro_de_rango(self):
        self.comprobar_casos(estaEnRango, [
            ((5, 1, 20), True), ((10, 1, 20), True), ((-3, -5, 5), True),
            ((2.5, 1, 3), True), ((1, 1, 20), True), ((20, 1, 20), True)])   # límites incluidos

    def test_valores_fuera_de_rango(self):
        self.comprobar_casos(estaEnRango, [
            ((0, 1, 20), False), ((21, 1, 20), False), ((-1, 1, 20), False),
            ((20.0001, 1, 20), False), ((0.9999, 1, 20), False)])

    def test_rango_invertido_o_degenerado(self):
        self.comprobar_casos(estaEnRango, [
            ((5, 20, 1), False), ((5, 1, 0), False),                   # invertido = rango vacío
            ((5, 5, 5), True), ((0, 0, 0), True), ((6, 5, 5), False)])  # degenerado (min == max)

    def test_tipos_invalidos(self):
        self.comprobar_excepciones(estaEnRango, [
            ("5", 1, 20), (5, "1", 20), (5, 1, "20"), (None, 1, 20), (5, None, 20),
            (True, 0, 2), ([5], 1, 20), (5, 1, [20])], TypeError)


class TestEstaEnLista(PruebasParametrizadas):
    def test_elemento_presente(self):
        self.comprobar_casos(estaEnLista, [
            ((6, LISTA), True), ((19, LISTA), True), ((1, LISTA), True), ((2.0, LISTA), True)])

    def test_elemento_ausente(self):
        self.comprobar_casos(estaEnLista, [
            ((8, LISTA), False), ((0, LISTA), False), ((None, LISTA), False),
            (("6", LISTA), False), ((20, LISTA), False)])

    def test_casos_especiales_y_tipos(self):
        self.comprobar_casos(estaEnLista, [
            ((1, []), False), ((5, ()), False),                         # contenedores vacíos
            (("a", ["a", "b"]), True), ((3, (3, 4)), True),             # otros tipos
            ((True, [1, 0]), False), ((False, [0]), False),             # bool != int
            ((True, [True]), True), ((1, [True]), False)])

    def test_lista_invalida(self):
        self.comprobar_excepciones(estaEnLista, [
            (1, None), (1, 123), (1, "123"), (1, {1, 2}), (1, {"a": 1})], TypeError)


if __name__ == "__main__":
    unittest.main()
