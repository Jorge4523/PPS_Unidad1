# -*- coding: utf-8 -*-
"""
Tarea 5 - Ejecución de la suite pytest sobre las 3 funciones.
Autor: Jorge Peña Sobrado | Curso: CETI | Asignatura: PPS
"""

import sys
import pytest


def main():
    print("=== Suite de Tests Pytest (PPS - Jorge Peña Sobrado - CETI) ===")
    sys.exit(pytest.main(["-v", "tests"]))


if __name__ == "__main__":
    main()
