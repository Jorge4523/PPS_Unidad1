# Tarea 4 - Suite de Tests con `unittest`

**Autor:** Jorge Peña Sobrado  
**Curso:** CETI  
**Asignatura:** Puesta en Producción Segura (PPS)

## Descripción
Suite de pruebas unitarias desarrollada con `unittest` para comprobar las tres funciones de las tareas anteriores (`esBinario`, `estaEnRango` y `estaEnLista`), incluyendo casos límite y entradas no válidas.

## Estructura del proyecto
```text
tarea4_unittest/
├── src/
│   ├── __init__.py
│   ├── main.py
│   └── funciones/
│       ├── __init__.py
│       ├── binario.py
│       └── lista.py
├── tests/
│   ├── __init__.py
│   └── test_suite_unittest.py
├── .venv/
├── .gitignore
├── requirements.txt
└── README.md
```

## Ejecución de los tests
```bash
python -m unittest discover -s tests -v
```
