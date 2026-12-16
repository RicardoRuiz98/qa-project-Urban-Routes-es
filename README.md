# Urban Routes - Pruebas automatizadas con Selenium y Pytest

## Descripción del proyecto

Este proyecto contiene pruebas automatizadas para verificar distintas
funcionalidades de la aplicación web **Urban Routes**. La automatización
está desarrollada en Python con Selenium WebDriver y utiliza Pytest para
organizar y ejecutar los casos de prueba.

Las pruebas interactúan con la aplicación como lo haría una persona
usuaria: configuran una ruta, seleccionan una tarifa y realizan acciones
relacionadas con los datos de contacto, el método de pago y los
servicios adicionales.

## Tecnologías y herramientas

-   **Python:** lenguaje utilizado para desarrollar la automatización.
-   **Selenium WebDriver:** permite interactuar con los elementos de la
    aplicación web.
-   **Pytest:** framework utilizado para ejecutar y organizar los casos
    de prueba.
-   **webdriver-manager:** administra la instalación del controlador de
    Chrome.
-   **Google Chrome:** navegador utilizado para ejecutar las pruebas.

## Estructura del proyecto

``` text
Ricardo_Ruiz_91a_sprint09/
├── data.py
├── helpers.py
├── page.py
├── test_main.py
└── .gitignore
```

  -----------------------------------------------------------------------
  Archivo                             Descripción
  ----------------------------------- -----------------------------------
  `data.py`                           Contiene la URL de Urban Routes y
                                      los datos de prueba, como las
                                      direcciones, el teléfono, los datos
                                      de la tarjeta y el mensaje para el
                                      conductor.

  `helpers.py`                        Contiene la función
                                      `retrieve_phone_code(driver)`,
                                      utilizada para recuperar el código
                                      de confirmación del teléfono desde
                                      los registros de rendimiento del
                                      navegador.

  `page.py`                           Contiene la clase
                                      `UrbanRoutesPage`, sus
                                      localizadores y los métodos para
                                      interactuar con la aplicación.

  `test_main.py`                      Contiene la clase `TestUrbanRoutes`
                                      y los casos de prueba automatizados
                                      con Pytest.
  -----------------------------------------------------------------------

## Funcionalidades cubiertas

La suite incluye pruebas para las siguientes acciones:

1.  **Configurar una ruta:** introducir y comprobar las direcciones de
    origen y destino.
2.  **Seleccionar la tarifa Comfort:** elegir la tarifa y verificar que
    esté seleccionada.
3.  **Introducir el número de teléfono:** abrir la sección
    correspondiente y comprobar el número ingresado.
4.  **Agregar un método de pago:** introducir los datos de una tarjeta y
    comprobar que se haya agregado.
5.  **Escribir un mensaje para el conductor:** ingresar y verificar el
    comentario.
6.  **Solicitar una manta y pañuelos:** activar la opción de artículos
    adicionales y comprobar su estado.
7.  **Solicitar dos helados:** incrementar el contador y comprobar que
    el resultado sea `2`.
8.  **Solicitar un taxi:** completar el flujo de confirmación telefónica
    y registro de tarjeta, solicitar el taxi y comprobar que aparezca el
    modal de búsqueda.

> **Nota sobre la cobertura:** los pasos se encuentran implementados
> como casos de prueba independientes. El caso `test_reserve_taxi`
> comprueba el flujo de confirmación telefónica, registro del método de
> pago y aparición del modal de búsqueda; las verificaciones del mensaje
> para el conductor, la manta y los pañuelos y los dos helados se
> realizan en sus respectivos casos de prueba.

## Requisitos previos

Antes de ejecutar el proyecto, asegúrate de contar con:

-   Python instalado.
-   Google Chrome instalado.
-   Acceso a la URL de la aplicación Urban Routes configurada para el
    proyecto.
-   Conexión a Internet para instalar las dependencias y permitir que
    `webdriver-manager` gestione ChromeDriver cuando sea necesario.

## Instalación y configuración

### 1. Clonar el repositorio

``` bash
git clone https://github.com/RicardoRuiz98/Ricardo_Ruiz_91a_sprint09.git
```

### 2. Entrar al directorio del proyecto

``` bash
cd Ricardo_Ruiz_91a_sprint09
```

### 3. Crear y activar un entorno virtual (recomendado)

En Windows:

``` bash
python -m venv venv
venv\Scripts\activate
```

En macOS o Linux:

``` bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Instalar las dependencias

``` bash
pip install pytest selenium webdriver-manager
```

### 5. Configurar los datos de prueba

Abre `data.py` y verifica que `urban_routes_url` contenga la URL de
Urban Routes generada para tu entorno.

En ese mismo archivo se encuentran los datos utilizados por las pruebas.
Actualízalos si el entorno requiere otros valores de prueba.

## Ejecución de las pruebas

Desde la raíz del proyecto, ejecuta:

``` bash
pytest test_main.py
```

Para ejecutar las pruebas mostrando el nombre de cada caso:

``` bash
pytest -v test_main.py
```

Pytest ejecutará los casos definidos en la clase `TestUrbanRoutes`. El
navegador Chrome se inicia desde la configuración de la clase y se
cierra al finalizar la ejecución.

## Consideraciones

-   La aplicación Urban Routes debe estar disponible en la URL
    configurada en `data.py`.
-   `helpers.py` contiene una función auxiliar proporcionada para
    recuperar el código de confirmación telefónica. Debe utilizarse
    después de solicitar el código en la aplicación.
-   El navegador debe permitir la captura de registros de rendimiento,
    ya que `retrieve_phone_code()` los utiliza para obtener el código.
-   Los datos de `data.py` son datos de prueba. No publiques números
    telefónicos, datos de tarjetas ni credenciales reales en un
    repositorio público.

## Repositorio

[GitHub -
Ricardo_Ruiz_91a_sprint09](https://github.com/RicardoRuiz98/Ricardo_Ruiz_91a_sprint09)
