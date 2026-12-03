# -*- coding: utf-8 -*-
"""
Módulo binario para la suite de tests unittest (Tarea 4).
Autor: Jorge Peña Sobrado | Curso: CETI | Asignatura: PPS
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
