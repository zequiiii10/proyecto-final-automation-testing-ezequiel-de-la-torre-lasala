
# Proyecto Final — Automation Testing QA

[![Automatizacion QA](https://github.com/zequiiii10/proyecto-final-automation-testing-ezequiel-de-la-torre-lasala/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/zequiiii10/proyecto-final-automation-testing-ezequiel-de-la-torre-lasala/actions/workflows/tests.yml)

**Autor:** Ezequiel de la Torre Lasala

## Descripción del proyecto

Este proyecto corresponde al Trabajo Final Integrador del curso de Automation Testing QA.

Consiste en el desarrollo de un framework de automatización de pruebas UI y API utilizando Python, Selenium WebDriver, Pytest y Requests.

El proyecto evoluciona los tres escenarios desarrollados durante la preentrega sobre SauceDemo e incorpora nuevas funcionalidades, aplicando el patrón de diseño Page Object Model (POM), parametrización, manejo de datos externos, generación de reportes HTML, logging, capturas de pantalla automáticas e integración continua mediante GitHub Actions.

El objetivo principal es desarrollar un framework organizado, reutilizable, mantenible y escalable, que facilite la incorporación de nuevos casos de prueba.

## Tecnologías utilizadas

- Python 3.12 y 3.13.
- Pytest.
- Selenium WebDriver.
- Requests.
- Pytest HTML.
- Page Object Model (POM).
- JSON.
- Git.
- GitHub.
- GitHub Actions.

El framework fue validado localmente en Windows 11 con Python 3.13.17 y en GitHub Actions sobre Linux con Python 3.12.16.

Se requiere Google Chrome y conexión a Internet. Selenium Manager administra automáticamente el driver compatible con el navegador.

## Sitios utilizados

### Pruebas UI

SauceDemo es una aplicación web de demostración que permite automatizar funcionalidades de comercio electrónico.

URL: https://www.saucedemo.com/

### Pruebas API

JSONPlaceholder es una API REST pública que permite realizar pruebas sobre diferentes endpoints y métodos HTTP.

URL: https://jsonplaceholder.typicode.com/

## Estructura del proyecto

```text
proyecto-final-automation-testing/
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── pages/
│   ├── __init__.py
│   ├── base_page.py
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
│
├── tests/
│   ├── ui/
│   │   ├── test_login.py
│   │   ├── test_inventory.py
│   │   ├── test_cart.py
│   │   └── test_checkout.py
│   │
│   └── api/
│       └── test_posts.py
│
├── data/
│   ├── login_data.json
│   ├── products.json
│   ├── checkout_data.json
│   └── api_data.json
│
├── utils/
│   ├── __init__.py
│   ├── api_client.py
│   └── data_loader.py
│
├── reports/
│   ├── screenshots/
│   ├── reporte.html
│   └── ejecucion.log
│
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .gitignore
├── GUIA_ENTREGA.md
└── README.md
```

Los archivos de reportes, logs y capturas de pantalla se generan durante la ejecución de las pruebas.

### Descripción de los directorios

| Directorio o archivo | Descripción |
|---|---|
| pages/ | Clases y métodos correspondientes al patrón Page Object Model. |
| tests/ui/ | Casos de prueba funcionales de la interfaz gráfica. |
| tests/api/ | Casos de prueba de la API REST. |
| data/ | Archivos JSON con los datos utilizados en las pruebas. |
| utils/ | Funciones auxiliares, cliente HTTP y lector de archivos JSON. |
| reports/ | Reportes HTML, registros de ejecución y capturas de pantalla. |
| .github/workflows/ | Configuración de integración continua. |
| conftest.py | Fixtures de Pytest y gestión automática de evidencias. |
| pytest.ini | Configuración general de Pytest, markers y logging. |
| requirements.txt | Dependencias necesarias para ejecutar el proyecto. |

## Page Object Model (POM)

El framework implementa el patrón de diseño Page Object Model para separar la lógica de las pruebas de la lógica de interacción con la interfaz gráfica.

Cada página de SauceDemo se representa mediante una clase que contiene sus localizadores y métodos correspondientes.

Las clases principales son:

- BasePage: contiene métodos reutilizables para interactuar con elementos, realizar clics, completar campos y aplicar esperas explícitas.
- LoginPage: administra las acciones relacionadas con el inicio de sesión.
- InventoryPage: administra el catálogo de productos, ordenamiento y agregado al carrito.
- CartPage: administra las acciones relacionadas con el carrito de compras.
- Checkout Pages: administran las diferentes etapas del proceso de compra.

Esta implementación permite mejorar la organización del código, evitar duplicaciones y facilitar el mantenimiento del framework.

## Requisitos previos

Antes de ejecutar el proyecto, es necesario contar con:

- Python 3.12 o 3.13.
- Git.
- Google Chrome.
- Conexión a Internet.
- Un editor de código, preferentemente Visual Studio Code.

## Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/zequiiii10/proyecto-final-automation-testing-ezequiel-de-la-torre-lasala.git
```

### 2. Ingresar al directorio del proyecto

```bash
cd proyecto-final-automation-testing-ezequiel-de-la-torre-lasala
```

### 3. Crear un entorno virtual

En Windows (PowerShell):

```powershell
py -3.13 -m venv .venv
```

Si se utiliza Python 3.12:

```powershell
py -3.12 -m venv .venv
```

En Linux o macOS:

```bash
python3 -m venv .venv
```

### 4. Activar el entorno virtual

En Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

En Linux o macOS:

```bash
source .venv/bin/activate
```

### 5. Instalar las dependencias

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 6. Verificar las dependencias instaladas

```bash
python -m pip check
```

## Ejecución de las pruebas

Todos los comandos deben ejecutarse desde el directorio raíz del proyecto, con el entorno virtual activado.

### Visualizar los casos de prueba disponibles

```bash
python -m pytest --collect-only
```

### Ejecutar todas las pruebas

```bash
python -m pytest -v
```

### Ejecutar todas las pruebas en modo headless

```bash
python -m pytest --headless -v
```

El modo headless permite ejecutar las pruebas UI sin visualizar la ventana del navegador.

### Ejecutar únicamente las pruebas UI

```bash
python -m pytest -m ui -v
```

### Ejecutar las pruebas UI en modo headless

```bash
python -m pytest -m ui --headless -v
```

### Ejecutar únicamente las pruebas API

```bash
python -m pytest -m api -v
```

### Ejecutar las pruebas Smoke

```bash
python -m pytest -m smoke --headless -v
```

### Volver a ejecutar las últimas pruebas fallidas

```bash
python -m pytest --lf --headless -v
```

## Casos de prueba

### Pruebas UI — SauceDemo

| ID | Caso de prueba | Resultado esperado |
|---|---|---|
| UI01 | Inicio de sesión válido | Acceso correcto al catálogo de productos. |
| UI02 | Verificación del catálogo | Se visualizan los 6 productos y la mochila esperada. |
| UI03 | Agregar producto al carrito | El contador muestra 1 y el producto aparece en el carrito. |
| UI04 | Inicio de sesión inválido | Se visualiza el mensaje de error correspondiente. |
| UI05 | Eliminar producto del carrito | El carrito queda vacío. |
| UI06 | Ordenar productos por precio | Los productos se ordenan de menor a mayor precio. |
| UI07 | Checkout completo | Se visualiza la confirmación de compra. |

Mediante la parametrización de los escenarios de inicio de sesión se obtienen un total de 10 ejecuciones de pruebas UI.

### Escenarios de inicio de sesión

| Escenario | Tipo |
|---|---|
| Usuario standard_user | Positivo |
| Usuario problem_user | Positivo |
| Contraseña incorrecta | Negativo |
| Usuario bloqueado | Negativo |
| Usuario vacío | Negativo |

### Pruebas API — JSONPlaceholder

| ID | Caso de prueba | Método HTTP | Estado esperado |
|---|---|---|---|
| API01 | Obtener publicaciones | GET | 200 OK |
| API02 | Obtener una publicación específica | GET | 200 OK |
| API03 | Crear una publicación | POST | 201 Created |
| API04 | Eliminar una publicación | DELETE | 200 OK |
| API05 | Obtener una publicación inexistente | GET | 404 Not Found |
| API06 | Obtener publicación y comentarios relacionados | GET | 200 OK |

Las pruebas de API verifican:

- Códigos de estado HTTP.
- Estructura de las respuestas JSON.
- Contenido de las respuestas.
- Identificadores de recursos.
- Escenarios positivos y negativos.
- Encadenamiento de peticiones.

JSONPlaceholder simula las operaciones de escritura. Las solicitudes POST y DELETE no generan cambios persistentes en el servidor.

Por este motivo, el escenario de encadenamiento consiste en obtener una publicación existente y posteriormente consultar sus comentarios, utilizando el identificador obtenido en la primera respuesta.

### Resumen de casos de prueba

| Categoría | Funciones de prueba | Ejecuciones |
|---|---:|---:|
| UI | 7 | 10 |
| API | 6 | 6 |
| Total | 13 | 16 |

## Parametrización y datos externos

El framework utiliza archivos JSON para almacenar los datos necesarios para ejecutar las pruebas.

Los archivos contienen información relacionada con:

- Credenciales válidas e inválidas.
- Mensajes de error esperados.
- Productos utilizados en las pruebas.
- Datos personales ficticios para el checkout.
- Datos utilizados en las peticiones API.

La lectura de estos archivos se realiza mediante el módulo data_loader.py.

Se utiliza pytest.mark.parametrize para ejecutar un mismo caso de prueba con diferentes conjuntos de datos, evitando duplicaciones de código.

Las credenciales utilizadas corresponden a usuarios públicos de la aplicación de demostración SauceDemo.

## Fixtures e independencia de las pruebas

El archivo conftest.py contiene las fixtures utilizadas durante la ejecución del framework.

Cada prueba UI inicializa su propia instancia de Chrome y cierra el navegador al finalizar.

Cada prueba API utiliza su propia sesión HTTP, que se cierra después de la ejecución.

Esto permite que los casos de prueba sean independientes entre sí y evita que el estado de una prueba interfiera con las demás.

También se utilizan esperas explícitas mediante WebDriverWait y Expected Conditions para mejorar la sincronización con los elementos de la interfaz gráfica.

## Reportes HTML

El framework utiliza pytest-html para generar reportes visuales de las ejecuciones.

Los reportes se generan automáticamente en:

```text
reports/reporte.html
```

Para abrir el reporte desde PowerShell:

```powershell
start reports/reporte.html
```

El reporte incluye:

- Cantidad de pruebas ejecutadas.
- Cantidad de pruebas aprobadas.
- Cantidad de pruebas fallidas.
- Duración individual de cada prueba.
- Duración total de la ejecución.
- Información del entorno de ejecución.
- Detalles de errores.
- Capturas de pantalla de pruebas UI fallidas, cuando el navegador está disponible.

### Interpretación de los resultados

| Estado | Descripción |
|---|---|
| Passed | La prueba se ejecutó correctamente y cumplió las validaciones. |
| Failed | La prueba no cumplió alguna validación o condición esperada. |
| Error | Ocurrió un error durante la preparación o finalización de la prueba. |
| Skipped | La prueba fue omitida. |

## Capturas de pantalla automáticas

Cuando una prueba UI falla y el navegador está disponible, el framework captura automáticamente una imagen del estado actual de la aplicación.

Las capturas se almacenan en:

```text
reports/screenshots/
```

Cada archivo contiene el nombre del caso de prueba y la fecha y hora del fallo.

Ejemplo:

```text
tests_ui_test_cart_py__test_eliminar_producto_20261203_171305_349990.png
```

Además, las capturas se incorporan al reporte HTML para facilitar el análisis de los errores.

Esta funcionalidad se implementa mediante el hook pytest_runtest_makereport.

Los fallos de API o los errores ocurridos antes de inicializar el navegador no generan capturas de pantalla de UI.

## Logging

El framework incorpora un sistema de logging utilizando la biblioteca logging de Python.

El archivo de registro se genera automáticamente en:

```text
reports/ejecucion.log
```

Durante la ejecución se registran:

- Inicialización y cierre del navegador.
- Interacciones con elementos de la interfaz.
- Clics en botones.
- Ingreso de datos.
- Peticiones HTTP.
- Códigos de respuesta HTTP.
- Tiempos de respuesta de la API.
- Generación de capturas de pantalla.
- Errores durante la ejecución.

Los reportes HTML y logs se regeneran en cada ejecución. Las capturas de pantalla utilizan nombres únicos para conservar las evidencias anteriores.

## Integración continua — GitHub Actions

El proyecto incorpora un workflow de integración continua mediante GitHub Actions.

El archivo de configuración se encuentra en:

```text
.github/workflows/tests.yml
```

El workflow permite ejecutar automáticamente las pruebas cuando:

- Se realiza un push al repositorio.
- Se crea o actualiza un pull request.
- Se inicia una ejecución manual desde GitHub Actions.

### Etapas del workflow

1. Obtener el código del repositorio.
2. Configurar Python 3.12.
3. Instalar las dependencias.
4. Verificar la disponibilidad de Google Chrome.
5. Ejecutar todas las pruebas en modo headless.
6. Almacenar los reportes como artefactos.

### Artefactos de ejecución

El workflow está configurado para almacenar las evidencias bajo el nombre:

```text
reportes-qa
```

Para acceder a los reportes:

1. Ingresar al repositorio de GitHub.
2. Seleccionar la pestaña Actions.
3. Seleccionar una ejecución del workflow Automatizacion QA.
4. Buscar la sección Artifacts.
5. Descargar reportes-qa, si está disponible.

El almacenamiento de artefactos está configurado para ejecutarse incluso cuando alguna prueba falla.

## Control de versiones

El proyecto utiliza Git y GitHub para administrar el código fuente y mantener un historial de desarrollo.

Se utilizaron ramas de desarrollo para implementar funcionalidades, realizar correcciones y posteriormente integrar los cambios en la rama principal.

Entre las actividades realizadas se encuentran:

- Implementación del patrón Page Object Model.
- Desarrollo de pruebas UI.
- Incorporación de pruebas API.
- Configuración de reportes y logging.
- Configuración de GitHub Actions.
- Corrección de interacciones de Selenium.
- Actualización de la documentación.

La rama main contiene la versión integrada del proyecto.

## Resultados de ejecución

El framework fue ejecutado y validado el 3 de diciembre de 2026.

### Ejecución local

| Indicador | Resultado |
|---|---|
| Sistema operativo | Windows 11 |
| Versión de Python | 3.13.17 |
| Versión de Pytest | 9.2.0 |
| Versión de pytest-html | 4.2.0 |
| Pruebas ejecutadas | 16 |
| Pruebas aprobadas | 16 |
| Pruebas fallidas | 0 |
| Pruebas omitidas | 0 |
| Tasa de éxito | 100% |
| Duración total | Aproximadamente 51 segundos |

### Resultados por categoría

| Tipo de prueba | Ejecutadas | Aprobadas | Fallidas |
|---|---:|---:|---:|
| UI (Selenium) | 10 | 10 | 0 |
| API (Requests) | 6 | 6 | 0 |
| Total | 16 | 16 | 0 |

### Ejecución en GitHub Actions

| Indicador | Resultado |
|---|---|
| Sistema operativo | Linux |
| Versión de Python | 3.12.16 |
| Rama | main |
| Estado de la ejecución validada | Success |
| Duración del workflow exitoso | 42 segundos |

## Correcciones durante el desarrollo

Durante las primeras ejecuciones locales se detectaron problemas relacionados con las interacciones de Selenium en el carrito de compras y el proceso de checkout.

Se realizaron mejoras en los métodos de interacción mediante:

- Implementación de ActionChains.
- Posicionamiento de elementos mediante scrollIntoView.
- Esperas explícitas para comprobar los cambios de estado.
- Validaciones de navegación entre páginas.
- Incorporación de registros adicionales al sistema de logging.

Las correcciones fueron desarrolladas en la rama:

```text
fix/ui-interactions
```

Posteriormente, fueron integradas en la rama main.

Luego de realizar las modificaciones, se ejecutaron nuevamente las pruebas fallidas y la totalidad de las pruebas UI para comprobar que los cambios no afectaran las funcionalidades previamente validadas.

Durante la validación en GitHub Actions también se observó un comportamiento intermitente en algunas interacciones de Selenium. Una nueva ejecución del mismo commit finalizó correctamente.

## Limitaciones y consideraciones

El framework depende de aplicaciones públicas externas, por lo que las ejecuciones pueden verse afectadas por:

- Disponibilidad de los servicios.
- Problemas de conectividad.
- Cambios en la interfaz gráfica.
- Modificaciones en los endpoints de la API.
- Diferencias entre entornos de ejecución.
- Fallos intermitentes de sincronización.

Una ejecución exitosa no garantiza que no puedan producirse fallos en futuras ejecuciones. Ante cualquier error, se recomienda revisar los reportes HTML, logs y capturas de pantalla antes de realizar modificaciones en el código.

## Conclusión

El proyecto integra los conocimientos adquiridos durante el curso de Automation Testing QA mediante la implementación de un framework de automatización de pruebas UI y API.

Se aplicaron buenas prácticas de programación, organización del código, Page Object Model, parametrización, manejo de datos externos, generación de reportes, logging, control de versiones e integración continua.

La ejecución integral local obtuvo un resultado de 16 pruebas aprobadas sobre 16 ejecutadas, sin errores ni fallos. También se obtuvo una ejecución exitosa mediante GitHub Actions en la rama principal.

El framework cuenta con una estructura que facilita su mantenimiento, reutilización y ampliación mediante la incorporación de nuevos casos de prueba.

## Referencias

- SauceDemo: https://www.saucedemo.com/
- JSONPlaceholder: https://jsonplaceholder.typicode.com/guide/
- Python: https://www.python.org/
- Pytest: https://docs.pytest.org/
- Selenium: https://www.selenium.dev/documentation/
- Requests: https://requests.readthedocs.io/
- Pytest HTML: https://pytest-html.readthedocs.io/
- Git: https://git-scm.com/
- GitHub Actions: https://docs.github.com/en/actions

---

**Autor:** Ezequiel de la Torre Lasala

**Proyecto Final Integrador — Automation Testing QA**

**Diciembre de 2026**
