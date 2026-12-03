# Tarea 3 - Comprobador de Rango y Lista (`lista.py`)

**Autor:** Jorge Peña Sobrado  
**Curso:** CETI  
**Asignatura:** Puesta en Producción Segura (PPS)

## Descripción
Solución al ejercicio 3 de la página 35 del libro *Introducción a Python* de Jon Vadillo.  
El programa pide un número del 1 al 20, valida que esté en rango con `estaEnRango(valor, minimo, maximo)` y comprueba si aparece en `[6, 14, 11, 3, 2, 1, 15, 19]` mediante `estaEnLista(valor, lista)`.

## Estructura del proyecto
```text
tarea3_lista/
├── src/
│   ├── __init__.py
│   ├── lista.py
│   └── validaciones/
│       ├── __init__.py
│       └── funciones.py
├── tests/
│   ├── __init__.py
│   └── test_lista.py
├── .venv/
├── .gitignore
├── requirements.txt
└── README.md
```

## Ejecución
```bash
python -m src.lista
```

## Tests
```bash
python -m unittest discover -s tests -v
```
