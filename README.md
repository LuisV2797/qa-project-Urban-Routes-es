**Urban Routes — Proyecto de Automatización de Pruebas E2E** 🚕

📌 **Descripción del proyecto**

Este proyecto consiste en la automatización de pruebas End-to-End (E2E) de la aplicación web Urban Routes, una plataforma que permite configurar rutas y solicitar servicios de transporte.

El objetivo principal es validar el correcto funcionamiento de los componentes y funcionalidades principales de la aplicación mediante Selenium WebDriver y Python, utilizando Pytest para la ejecución y validación de los casos de prueba.

🛠️ **Tecnologías utilizadas**

- Python: Lenguaje de programación utilizado para desarrollar la automatización.

- Selenium WebDriver: Herramienta para interactuar con los elementos de la aplicación web.

- Pytest: Framework utilizado para ejecutar y organizar las pruebas automatizadas.

- Chrome WebDriver: Navegador utilizado para ejecutar las pruebas.

- XPath y CSS Selectors: Métodos utilizados para localizar elementos dentro del DOM.

- Page Object Model (POM): Patrón de diseño utilizado para organizar los localizadores y métodos de interacción con la página.

📂 **Estructura del proyecto**

El proyecto está organizado para separar los casos de prueba, los métodos de interacción con la aplicación y los datos utilizados durante la automatización.

qa-project-Urban-Routes-es/

│
├── README.md
│

├── Tests/
│   └── Test_urban_routes.py
│

├── Pages/
│   └── Urban_routes_page.py
│

├── Utils/
│   └── (Funciones auxiliares, si corresponde)
│

└── data/
    └── data.py

⚙️ **Configuración del proyecto**

1. Clonar el repositorio

Descargar el proyecto desde GitHub:

git clone URL_DE_TU_REPOSITORIO

Ingresar a la carpeta del proyecto:

cd qa-project-Urban-Routes-es

2. Instalar las dependencias

Instalar Python y las dependencias necesarias:

pip install selenium pytest

3. Configurar la URL de Urban Routes

Antes de ejecutar las pruebas, es necesario actualizar la dirección URL de la aplicación.

Abrir el archivo data/data.py.

Buscar la variable urban_routes_url.

Reemplazar su valor por la URL actual de Urban Routes proporcionada para ejecutar las pruebas.

Ejemplo:

urban_routes_url = "URL_DE_LA_APLICACION"

Importante: Se debe utilizar la URL vigente de la aplicación para que las pruebas puedan ejecutarse correctamente.

4. Ejecutar las pruebas automatizadas

Desde la terminal, ubicarse en la raíz del proyecto y ejecutar el siguiente comando:

python -m pytest Tests/Test_urban_routes.py -v

El parámetro -v permite visualizar de forma detallada los resultados de cada prueba.

✅ **Casos de prueba automatizados**

El proyecto incluye los siguientes casos de prueba:

Configurar la dirección de origen y destino.

Seleccionar la tarifa Comfort.

Ingresar y verificar el número de teléfono.

Agregar y verificar una tarjeta de crédito.

Escribir y verificar un mensaje para el conductor.

Solicitar una manta y pañuelos.

Solicitar dos helados.

Solicitar un taxi y verificar que aparezca el modal correspondiente al pedido.

🧩 **Implementación del patrón Page Object Model (POM)**

Se utiliza el patrón Page Object Model (POM) para mejorar la organización, reutilización y mantenimiento del código.

Este patrón permite:

Centralizar los localizadores de los elementos web.

Crear métodos reutilizables para interactuar con la aplicación.

Separar la lógica de automatización de los casos de prueba.

Facilitar la identificación y corrección de errores.

Mejorar la legibilidad y el mantenimiento del proyecto.

🎯 **Objetivo final**

Desarrollar una suite de pruebas automatizadas que permita verificar las principales funcionalidades de Urban Routes, garantizando una ejecución organizada, reutilizable y confiable mediante Python, Selenium WebDriver y Pytest.

