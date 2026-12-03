# -*- coding: utf-8 -*-
"""
Suite de tests unitarios con pytest para esBinario, estaEnRango y estaEnLista.
Autor: Jorge Peña Sobrado | Curso: CETI | Asignatura: PPS
"""

import pytest
from src.funciones import esBinario, estaEnRango, estaEnLista


@pytest.fixture
def lista_objetivo():
    return [6, 14, 11, 3, 2, 1, 15, 19]


@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ("1001", True),
        ("0", True),
        ("1", True),
        ("00001111", True),
        ("Hola", False),
        ("10201", False),
        ("0b101", False),
        ("-101", False),
        ("10.01", False),
        ("", False),
        ("   ", False),
        (" 101", False),
        ("101\n", False),
        (None, False),
        (1001, False),
        (["1", "0"], False),
        (True, False),
    ],
)
def test_es_binario(entrada, esperado):
    assert esBinario(entrada) is esperado


@pytest.mark.parametrize(
    "valor, minimo, maximo, esperado",
    [
        (10, 1, 20, True),
        (1, 1, 20, True),
        (20, 1, 20, True),
        (0, -5, 5, True),
        (2.5, 1.0, 3.0, True),
        (5, 5, 5, True),
        (0, 1, 20, False),
        (21, 1, 20, False),
        (-10, -5, 5, False),
        (10, 20, 1, False),
    ],
)
def test_esta_en_rango_valores(valor, minimo, maximo, esperado):
    assert estaEnRango(valor, minimo, maximo) is esperado


@pytest.mark.parametrize(
    "valor, minimo, maximo",
    [
        ("10", 1, 20),
        (None, 1, 20),
        (True, 0, 2),
        (10, "1", 20),
        (10, 1, None),
    ],
)
def test_esta_en_rango_tipos_invalidos(valor, minimo, maximo):
    with pytest.raises(TypeError):
        estaEnRango(valor, minimo, maximo)


@pytest.mark.parametrize(
    "valor, esperado",
    [
        (6, True),
        (19, True),
        (1, True),
        (7, False),
        (-1, False),
        ("6", False),
        (None, False),
        (True, False),
    ],
)
def test_esta_en_lista(lista_objetivo, valor, esperado):
    assert estaEnLista(valor, lista_objetivo) is esperado


def test_esta_en_lista_vacia_y_bool():
    assert estaEnLista(1, []) is False
    assert estaEnLista(1, [True, False]) is False
    assert estaEnLista(True, [True, False]) is True


@pytest.mark.parametrize("coleccion_invalida", [None, 12345, "abc"])
def test_esta_en_lista_tipo_invalido(coleccion_invalida):
    with pytest.raises(TypeError):
        estaEnLista(1, coleccion_invalida)
