# -*- coding: utf-8 -*-
"""
Tarea 3 - Ejercicio 3 pág. 35 de "Introducción a Python" (Jon Vadillo) - lista.py
Autor: Jorge Peña Sobrado
Curso: CETI | Asignatura: PPS
"""

try:
    from src.validaciones.funciones import estaEnRango, estaEnLista
except ImportError:
    from validaciones.funciones import estaEnRango, estaEnLista


LISTA_OBJETIVO = [6, 14, 11, 3, 2, 1, 15, 19]
MINIMO = 1
MAXIMO = 20


def main():
    print("=== Comprobador de Rango y Lista (PPS - Jorge Peña Sobrado - CETI) ===")
    entrada = input(f"Introduce un número entero del {MINIMO} al {MAXIMO}: ").strip()

    try:
        numero = int(entrada)
    except ValueError:
        print(f"Error: '{entrada}' no es un número entero válido.")
        return

    if not estaEnRango(numero, MINIMO, MAXIMO):
        print(f"El número {numero} NO está dentro del rango permitido ({MINIMO}-{MAXIMO}).")
        return

    print(f"El número {numero} está dentro del rango ({MINIMO}-{MAXIMO}).")
    if estaEnLista(numero, LISTA_OBJETIVO):
        print(f"¡El número {numero} SÍ se encuentra en la lista {LISTA_OBJETIVO}!")
    else:
        print(f"El número {numero} NO se encuentra en la lista {LISTA_OBJETIVO}.")


if __name__ == "__main__":
    main()
