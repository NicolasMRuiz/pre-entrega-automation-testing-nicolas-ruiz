# Pre-Entrega Automation Testing - Saucedemo

## Propósito
Automatización de flujos básicos en saucedemo.com utilizando Selenium, Pytest y Python.

## Tecnologías
- Python
- Selenium WebDriver
- Pytest
- pytest-html

## Instalación
```bash
python -m venv venv
source venv/bin/activate  # o venv\Scripts\activate en Windows
pip install -r requirements.txt
```

## Ejecución
```bash
pytest -v --html=reports/reporte.html
```

## Estructura del proyecto
- `tests/`: Casos de prueba
- `utils/`: Funciones auxiliares
- `reports/`: Reportes y capturas
- `conftest.py`: Configuración de Pytest y Selenium

## Resultados
Los reportes se generan en `reports/reporte.html` y las capturas automáticas en `reports/screenshots/`.
