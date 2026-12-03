# -*- coding: utf-8 -*-
"""
Tarea 4 - Ejecución de la suite unittest sobre las 3 funciones.
Autor: Jorge Peña Sobrado | Curso: CETI | Asignatura: PPS
"""

import unittest


def main():
    print("=== Suite de Tests UnitTest (PPS - Jorge Peña Sobrado - CETI) ===")
    loader = unittest.TestLoader()
    suite = loader.discover("tests")
    runner = unittest.TextTestRunner(verbosity=2)
    runner.run(suite)


if __name__ == "__main__":
    main()
