**Urban Routes — Proyecto de Automatización de Pruebas E2E 🚕**

**Descripción del proyecto**

Este proyecto consiste en la automatización de pruebas End-to-End (E2E) de la aplicación web Urban Routes, una plataforma que permite configurar rutas y solicitar servicios de transporte.

El objetivo principal es validar el correcto funcionamiento de los componentes y funcionalidades principales de la aplicación mediante Selenium WebDriver y Python, utilizando Pytest para la ejecución y validación de los casos de prueba.

**Tecnologías utilizadas 🛠**️

- **Python:** Lenguaje de programación utilizado para desarrollar la automatización.

- **Selenium WebDriver:** Herramienta para interactuar con los elementos de la aplicación web.

- **Pytest:** Framework utilizado para ejecutar y organizar las pruebas automatizadas.

- **Chrome WebDriver:** Navegador utilizado para ejecutar las pruebas.

- **XPath y CSS Selectors:** Métodos utilizados para localizar elementos dentro del DOM.

- **Page Object Model (POM):** Patrón de diseño utilizado para organizar los localizadores y métodos de interacción con la página.

**Estructura del proyecto 📂**

El proyecto está organizado para separar los casos de prueba de los métodos de interacción con la aplicación.

- Tests/: Contiene los casos de prueba automatizados.

- pages/: Contiene los localizadores y métodos de interacción con Urban Routes.

- data.py: Contiene los datos utilizados durante las pruebas.

- main.py: Contiene la lógica de automatización y las funciones auxiliares, según la organización actual del proyecto.

**Casos de prueba automatizados ✅**

1. Configurar la dirección (esta parte se ha escrito para ti como ejemplo).
2. Seleccionar la tarifa Comfort.
3. Rellenar el número de teléfono.
4. Agregar una tarjeta de crédito. 
5. Escribir un mensaje para el controlador. 
6. Pedir una manta y pañuelos. 
7. Pedir 2 helados. 
8. Aparece el modal para buscar un taxi.


**Implementación del patrón Page Object Model (POM)**

Se utiliza el patrón Page Object Model para mejorar la organización, reutilización y mantenimiento del código.

Este patrón permite:

- Centralizar los localizadores de los elementos web.

- Crear métodos reutilizables para interactuar con la aplicación. 
- Separar la lógica de automatización de los casos de prueba. 
- Facilitar la identificación y corrección de errores.


