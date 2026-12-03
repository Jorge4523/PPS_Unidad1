# Tarea 5 - Suite de Tests con `pytest`

**Autor:** Jorge Peña Sobrado  
**Curso:** CETI  
**Asignatura:** Puesta en Producción Segura (PPS)

## Descripción
Suite de pruebas unitarias equivalente a la Tarea 4, implementada con el framework de terceros `pytest` usando parametrización (`@pytest.mark.parametrize`), fixtures y comprobación de excepciones (`pytest.raises`).

## Estructura del proyecto
```text
tarea5_pytest/
├── src/
│   ├── __init__.py
│   ├── main.py
│   └── funciones/
│       ├── __init__.py
│       ├── binario.py
│       └── lista.py
├── tests/
│   ├── __init__.py
│   └── test_suite_pytest.py
├── .venv/
├── .gitignore
├── requirements.txt
└── README.md
```

## Instalación y ejecución
```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -v
```
