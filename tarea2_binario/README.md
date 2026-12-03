# Tarea 2 - Conversor Binario a Decimal (`binario.py`)

**Autor:** Jorge Peña Sobrado  
**Curso:** CETI  
**Asignatura:** Puesta en Producción Segura (PPS)

## Descripción
Programa en Python 3 que solicita al usuario un número binario, valida la entrada mediante la función `esBinario(strbinario)` y muestra su equivalente en decimal.

## Estructura del proyecto
```text
tarea2_binario/
├── src/
│   ├── __init__.py
│   ├── binario.py
│   └── conversor/
│       ├── __init__.py
│       └── funciones.py
├── tests/
│   ├── __init__.py
│   └── test_binario.py
├── .venv/
├── .gitignore
├── requirements.txt
└── README.md
```

## Ejecución
```bash
python -m src.binario
```

## Tests
```bash
python -m unittest discover -s tests -v
```
