# -*- coding: utf-8 -*-
"""
Módulo de funciones para validación y conversión de números binarios.
Autor: Jorge Peña Sobrado
Curso: CETI - Asignatura: PPS
"""


def esBinario(strbinario):
    """
    Devuelve True o False si la cadena de caracteres (strbinario) que se ha
    pasado como parámetro contiene una cadena binaria válida.
    """
    if not isinstance(strbinario, str) or len(strbinario) == 0:
        return False

    for caracter in strbinario:
        if caracter not in ("0", "1"):
            return False
    return True


def binarioADecimal(strbinario):
    """
    Convierte una cadena binaria válida a su valor entero en decimal.
    Lanza ValueError si la cadena no es binaria.
    """
    if not esBinario(strbinario):
        raise ValueError(f"La cadena '{strbinario}' no es un número binario válido.")
    return int(strbinario, 2)
