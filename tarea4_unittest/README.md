# Tarea 4 · Suite de tests con unittest

**Autor:** Jorge Peña Sobrado · CETI · Puesta en Producción Segura (PPS)

Suite de pruebas `unittest` para `esBinario`, `estaEnRango` y `estaEnLista`.

## Estructura
Ver el árbol de directorios en la memoria (`src/`, `tests/`, `.venv/`, `.gitignore`, `requirements.txt`).

## Uso
```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
# (los módulos src/binario y src/lista son los de las tareas 2 y 3)
```

## Tests
```bash
python -m unittest discover -s tests -v
```
