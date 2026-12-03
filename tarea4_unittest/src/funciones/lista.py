# -*- coding: utf-8 -*-
"""
Módulo lista para la suite de tests unittest (Tarea 4).
Autor: Jorge Peña Sobrado | Curso: CETI | Asignatura: PPS
"""


def _es_numero_valido(dato):
    """Comprueba que el dato sea int o float, descartando bool."""
    return isinstance(dato, (int, float)) and not isinstance(dato, bool)


def estaEnRango(valor, minimo, maximo):
    """
    Devuelve True o False determinando si valor se encuentra entre
    el mínimo y el máximo (ambos incluidos).
    """
    if not (_es_numero_valido(valor) and _es_numero_valido(minimo) and _es_numero_valido(maximo)):
        raise TypeError("Los parámetros valor, minimo y maximo deben ser números (int o float).")

    if minimo > maximo:
        return False

    return minimo <= valor <= maximo


def estaEnLista(valor, lista):
    """
    Devuelve True o False determinando si el valor está en la lista.
    """
    if not isinstance(lista, (list, tuple, set)):
        raise TypeError("El parámetro 'lista' debe ser una lista, tupla o conjunto.")

    if isinstance(valor, bool):
        return any(isinstance(elem, bool) and elem == valor for elem in lista)

    return any(not isinstance(elem, bool) and elem == valor for elem in lista)
