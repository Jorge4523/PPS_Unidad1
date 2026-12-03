# -*- coding: utf-8 -*-
"""
Tarea 2 - Conversor de binario a decimal (binario.py)
Autor: Jorge Peña Sobrado
Curso: CETI | Asignatura: PPS
"""

try:
    from src.conversor.funciones import esBinario, binarioADecimal
except ImportError:
    from conversor.funciones import esBinario, binarioADecimal


def main():
    print("=== Conversor Binario a Decimal (PPS - Jorge Peña Sobrado - CETI) ===")
    entrada = input("Introduce un número binario: ").strip()

    if esBinario(entrada):
        decimal = binarioADecimal(entrada)
        print(f"El número binario {entrada} en decimal es: {decimal}")
    else:
        print(f"Error: '{entrada}' no es un número binario válido (solo se permiten 0 y 1).")


if __name__ == "__main__":
    main()
