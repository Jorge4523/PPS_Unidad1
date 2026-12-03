r"""
    binario.py
    Validación y conversión de números binarios a decimal.
    El programa pregunta por teclado un número binario y muestra su
    valor en decimal; si la cadena no es binaria informa del error.

    Ultima Modificación. 03/12/2026
    Autor. Jorge Peña Sobrado (CETI - PPS)
    Dependencias. Ninguna (solo librería estándar de Python 3)
"""

# Únicos caracteres válidos en un número binario.
CARACTERES_BINARIOS = frozenset("01")


def esBinario(strbinario):
    """
    Devuelve True o False si la cadena de caracteres (strbinario) que se
    ha pasado como parámetro contiene una cadena binaria.

    Se considera binaria una cadena (str) NO vacía formada únicamente por
    los caracteres '0' y '1'. Cualquier otro valor devuelve False, sin
    lanzar excepciones: None, números, listas, cadenas vacías, espacios,
    prefijos como '0b', separadores '_' o dígitos Unicode no ASCII.

    >>> esBinario("1001")
    True
    >>> esBinario("Hola")
    False
    """
    # Un parámetro que no sea texto nunca puede ser una cadena binaria.
    if not isinstance(strbinario, str):
        return False
    # La cadena vacía no representa ningún número.
    if strbinario == "":
        return False
    # Se comprueba carácter a carácter (más estricto que str.isdigit(),
    # que aceptaría dígitos como '٢' o '²').
    return all(caracter in CARACTERES_BINARIOS for caracter in strbinario)


def binarioADecimal(strbinario):
    """
    Convierte una cadena binaria a su valor decimal (int).
    Lanza ValueError si la cadena no es un número binario válido.
    """
    if not esBinario(strbinario):
        raise ValueError(f"'{strbinario}' no es un número binario válido "
                         "(solo se permiten 0 y 1).")
    return int(strbinario, 2)


def ejecutar_programa():
    """Pide un número binario por teclado e imprime su valor decimal."""
    print("=== Conversor Binario a Decimal (PPS - Jorge Peña Sobrado - CETI) ===")
    entrada = input("Introduce un número binario: ").strip()
    if esBinario(entrada):
        print(f"El número binario {entrada} en decimal es: {binarioADecimal(entrada)}")
    else:
        print(f"Error: '{entrada}' no es un número binario válido (solo se permiten 0 y 1).")


# Evita que el programa se ejecute (y pida datos) al importar el módulo.
if __name__ == "__main__":
    ejecutar_programa()
