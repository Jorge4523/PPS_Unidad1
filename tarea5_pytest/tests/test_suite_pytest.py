"""
test_suite_pytest.py - Suite equivalente a la de la Tarea 4 pero con pytest
(framework de terceros). Usa @pytest.mark.parametrize, fixtures y pytest.raises.
Autor: Jorge Peña Sobrado (CETI - PPS)

Ejecutar:  python -m pytest -v
"""
import pytest

from src.binario.binario import esBinario
from src.lista.lista import estaEnRango, estaEnLista


@pytest.fixture
def lista_ejemplo():
    """Lista del ejercicio 3; cada test recibe una copia nueva."""
    return [6, 14, 11, 3, 2, 1, 15, 19]


# ------------------------- esBinario -------------------------
@pytest.mark.parametrize("entrada, esperado", [
    ("1001", True), ("0", True), ("1", True), ("00001111", True),          # binarias válidas
    ("Hola", False), ("10201", False), ("0b101", False), ("-101", False),  # no binarias
    ("10.01", False), ("", False), ("   ", False), (" 101", False), ("101\n", False),
    (None, False), (1001, False), ([1, 0, 1], False), (True, False)])      # tipos no válidos
def test_es_binario(entrada, esperado):
    assert esBinario(entrada) is esperado


# ------------------------- estaEnRango -------------------------
@pytest.mark.parametrize("valor, minimo, maximo, esperado", [
    (10, 1, 20, True), (1, 1, 20, True), (20, 1, 20, True),       # dentro (límites incluidos)
    (0, -5, 5, True), (2.5, 1.0, 3.0, True), (5, 5, 5, True),
    (0, 1, 20, False), (21, 1, 20, False), (-10, -5, 5, False),   # fuera
    (10, 20, 1, False)])                                          # rango invertido
def test_esta_en_rango_valores(valor, minimo, maximo, esperado):
    assert estaEnRango(valor, minimo, maximo) is esperado


@pytest.mark.parametrize("valor, minimo, maximo", [
    ("10", 1, 20), (None, 1, 20), (True, 0, 2), (10, "1", 20), (10, 1, None)])
def test_esta_en_rango_tipos_invalidos(valor, minimo, maximo):
    with pytest.raises(TypeError):
        estaEnRango(valor, minimo, maximo)


# ------------------------- estaEnLista -------------------------
@pytest.mark.parametrize("valor, esperado", [
    (6, True), (19, True), (1, True),                             # presentes
    (7, False), (-1, False), ("6", False), (None, False), (True, False)])   # ausentes
def test_esta_en_lista(valor, esperado, lista_ejemplo):
    assert estaEnLista(valor, lista_ejemplo) is esperado


def test_esta_en_lista_vacia_y_bool():
    assert estaEnLista(1, []) is False          # lista vacía
    assert estaEnLista(True, [1]) is False      # True no se confunde con 1
    assert estaEnLista(True, [True]) is True


@pytest.mark.parametrize("lista", [None, 12345, "abc"])
def test_esta_en_lista_tipo_invalido(lista):
    with pytest.raises(TypeError):
        estaEnLista(1, lista)
