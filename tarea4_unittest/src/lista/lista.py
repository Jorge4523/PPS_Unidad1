r"""
    lista.py
    Ejercicio 3 (pág. 35) de "Introducción a Python" (Jon Vadillo):
    se pide un número entero entre 1 y 20 y se indica si está dentro del
    rango permitido y si se encuentra en una lista predefinida.

    Ultima Modificación. 03/12/2026
    Autor. Jorge Peña Sobrado (CETI - PPS)
    Dependencias. Ninguna (solo librería estándar de Python 3)
"""

# Datos del ejercicio (constantes para poder cambiarlos en un solo sitio).
LISTA_EJEMPLO = [6, 14, 11, 3, 2, 1, 15, 19]
RANGO_MINIMO = 1
RANGO_MAXIMO = 20


def _esNumero(valor):
    """True si valor es int o float. bool se excluye: True/False no son números aquí."""
    return isinstance(valor, (int, float)) and not isinstance(valor, bool)


def estaEnRango(valor, minimo, maximo):
    """
    Devuelve True o False determinando que valor se encuentra entre el
    mínimo y el máximo (ambos incluidos).

    Lanza TypeError si algún argumento no es numérico (int/float, no bool).
    Un rango invertido (minimo > maximo) es un rango vacío: ningún valor
    puede estar dentro de él, por lo que se devuelve False.
    """
    for argumento in (valor, minimo, maximo):
        if not _esNumero(argumento):
            raise TypeError(f"Se esperaba un número y se recibió {type(argumento).__name__}.")
    return minimo <= valor <= maximo   # si minimo > maximo siempre es False


def estaEnLista(valor, lista):
    """
    Devuelve True o False determinando si el valor está en la lista.

    Lanza TypeError si lista no es una list o tuple. Un booleano solo
    coincide con otro booleano (así True no se confunde con el 1).
    """
    if not isinstance(lista, (list, tuple)):
        raise TypeError(f"Se esperaba una lista y se recibió {type(lista).__name__}.")
    esBool = isinstance(valor, bool)
    return any(elemento == valor and isinstance(elemento, bool) == esBool
               for elemento in lista)


def ejecutar_programa():
    """Pide un número por teclado y muestra si está en rango y en la lista."""
    print("=== Comprobador de Rango y Lista (PPS - Jorge Peña Sobrado - CETI) ===")
    texto = input(f"Introduce un número entero del {RANGO_MINIMO} al {RANGO_MAXIMO}: ")
    try:
        numero = int(texto)
    except ValueError:
        print(f"Error: '{texto.strip()}' no es un número entero.")
        return

    if not estaEnRango(numero, RANGO_MINIMO, RANGO_MAXIMO):
        print(f"El número {numero} NO está dentro del rango permitido "
              f"({RANGO_MINIMO}-{RANGO_MAXIMO}).")
        return
    print(f"El número {numero} está dentro del rango ({RANGO_MINIMO}-{RANGO_MAXIMO}).")

    if estaEnLista(numero, LISTA_EJEMPLO):
        print(f"¡El número {numero} SÍ se encuentra en la lista {LISTA_EJEMPLO}!")
    else:
        print(f"El número {numero} NO se encuentra en la lista {LISTA_EJEMPLO}.")


if __name__ == "__main__":
    ejecutar_programa()
