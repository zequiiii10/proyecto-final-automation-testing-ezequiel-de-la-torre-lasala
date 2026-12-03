# Proyecto final — Automation Testing QA

**Autor:** Ezequiel de la Torre Lasala

Framework de automatización de pruebas UI y API en Python. Evoluciona los tres escenarios de la preentrega sobre SauceDemo y agrega Page Object Model, datos externos, pruebas de API y CI/CD.

## Tecnologías
Python 3.12 recomendado, Pytest, Selenium WebDriver, Requests, pytest-html, Git y GitHub Actions. Se requiere Google Chrome e Internet; Selenium Manager administra el driver compatible.

## Estructura
```text
.github/workflows/  Integración continua
pages/              Page Objects y acciones de UI
tests/ui/           Pruebas funcionales de SauceDemo
tests/api/          Pruebas REST de JSONPlaceholder
data/               Datos de prueba JSON
utils/              Cliente HTTP y lector JSON
reports/            HTML, logs y capturas (generados al ejecutar)
conftest.py         Fixtures y hook de evidencias
pytest.ini          Configuración, markers y logging
requirements.txt    Dependencias
```

## Instalación en Windows (PowerShell)
```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```
En Linux/macOS: `python3 -m venv .venv` y `.venv/bin/python -m pip install -r requirements.txt`.
Los comandos siguientes usan el Python del entorno virtual; en Windows, reemplazar `python` por `.\.venv\Scripts\python.exe` si no se activó el entorno.

## Ejecución
```bash
python -m pytest --collect-only
python -m pytest
python -m pytest --headless
python -m pytest -m ui --headless
python -m pytest -m api
python -m pytest -m smoke --headless
```
Ejecutar desde la raíz. Cada prueba UI abre y cierra su propio navegador; cada prueba API usa su propia sesión HTTP. No hay dependencia entre tests. Las esperas explícitas evitan pausas fijas. Las credenciales incluidas son públicas del sitio demo.

## Casos de prueba
| ID | Escenario | Resultado esperado |
|---|---|---|
| UI01 | Login válido (2 datos) | Catálogo visible |
| UI02 | Catálogo | 6 productos y mochila presente |
| UI03 | Agregar al carrito | Contador 1 y producto presente |
| UI04 | Login negativo (3 datos) | Mensaje de error correspondiente |
| UI05 | Eliminar del carrito | Carrito vacío |
| UI06 | Ordenar por precio | Orden ascendente |
| UI07 | Checkout completo | Confirmación de compra |
| API01 | GET /posts | 200 y estructura válida |
| API02 | GET /posts/1 | 200 e ID correcto |
| API03 | POST /posts | 201 y contenido enviado |
| API04 | DELETE /posts/1 | 200 y objeto vacío |
| API05 | GET recurso inexistente | 404 y objeto vacío |
| API06 | GET publicación y comentarios | 200 y postId relacionado |

Total esperado: 13 funciones de prueba, 16 ejecuciones por parametrización. JSONPlaceholder simula escrituras: POST y DELETE no persisten cambios. Por eso el encadenamiento relaciona una publicación existente con sus comentarios.

## Reportes y evidencias
Abrir `reports/reporte.html` en Chrome. Muestra resultado, duración, detalles y capturas embebidas cuando falla una prueba UI con navegador disponible. `reports/ejecucion.log` registra acciones y estados HTTP. Las capturas PNG se guardan en `reports/screenshots/` con nombre de test y fecha/hora. Los reportes y logs se regeneran en cada ejecución; las capturas tienen nombres únicos. Un fallo de inicio del navegador o de una API no produce una captura UI.

## CI/CD
En GitHub, pestaña Actions, seleccionar el workflow Automatizacion QA. Se ejecuta con push, pull request o manualmente. El artefacto reportes-qa contiene las evidencias incluso si fallan pruebas. Los sitios externos pueden sufrir caídas o cambios; revisar el log antes de atribuir un fallo al código.

## Referencias
- https://www.saucedemo.com/
- https://jsonplaceholder.typicode.com/guide/
- https://docs.pytest.org/
- https://www.selenium.dev/documentation/

## Validación pendiente antes de entregar
Instalar dependencias y ejecutar la suite real. No se incluyen resultados de pruebas inventados. Consultar GUIA_ENTREGA.md para publicar con ramas y commits.
