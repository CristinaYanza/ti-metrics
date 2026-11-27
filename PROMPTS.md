# Bitácora de uso de IA — TI-Metrics

**Asignatura:** Programación II  
**Estudiante:** Jennyfer Yanza  
**Proyecto:** TI-Metrics — Engine de Analítica de Logs y Monitoreo de Infraestructura

## Registro de Prompt #1: Organización inicial del proyecto

- **Fecha:** 2026-09-25
- **Módulo/Función:** Estructura inicial del proyecto.
- **Prompt enviado:** Solicité orientación para comprender cómo iniciar el proyecto TI-Metrics y organizar sus archivos utilizando Python.
- **Respuesta de la IA:** Recibí una explicación sobre cómo separar las responsabilidades del programa, diferenciando la lectura de datos, el procesamiento de registros y la generación de reportes.
- **Análisis crítico:** La organización por módulos facilita la comprensión y el mantenimiento del programa. Sin embargo, fue necesario identificar qué archivos y funcionalidades correspondían a los requerimientos del primer avance.
- **Solución final aplicada:** Organicé el proyecto en carpetas para los datos de entrada, los analizadores, los servicios y los reportes, dejando una estructura que pudiera ampliarse en los siguientes hitos.

## Registro de Prompt #2: Lectura de archivos CSV y JSON

- **Fecha:** 2026-09-25
- **Módulo/Función:** `src/parsers/csv_parser.py` y `src/parsers/json_parser.py`.
- **Prompt enviado:** Solicité ayuda para definir datos de prueba en archivos CSV y JSON y comprender cómo estructurarlos para analizar registros.
- **Respuesta de la IA:** Recibí ejemplos de registros con direcciones IP, códigos HTTP y valores relacionados con el consumo de recursos.
- **Análisis crítico:** Los datos de prueba permiten verificar la lectura de distintos formatos y el cálculo de métricas. Fue necesario comprobar que la estructura de cada registro coincidiera con la que esperaba el programa.
- **Solución final aplicada:** Utilicé los archivos `logs.csv` y `events.json` como fuentes de datos para ejecutar el programa y revisar los registros procesados.

## Registro de Prompt #3: Consulta de información geográfica

- **Fecha:** 2026-09-25
- **Módulo/Función:** `src/services/geo_service.py`.
- **Prompt enviado:** Solicité orientación para elegir una API que permitiera obtener información geográfica aproximada a partir de una dirección IP y utilizarla desde Python.
- **Respuesta de la IA:** Recibí una explicación sobre IP-API y el uso de la biblioteca `requests` para realizar solicitudes HTTP.
- **Análisis crítico:** La consulta depende de un servicio externo, por lo que pueden presentarse errores de conexión, límites de uso o respuestas incompletas. Por ello, es importante comprobar el estado de la respuesta antes de utilizar sus datos.
- **Solución final aplicada:** Integré las consultas a IP-API en el proyecto y comprobé que las solicitudes de prueba devolvieran respuestas satisfactorias.

## Registro de Prompt #4: Comprobación de resultados

- **Fecha:** 2026-10-10
- **Módulo/Función:** `src/main.py` y `src/services/report_service.py`.
- **Prompt enviado:** Solicité ayuda para comprender los resultados del programa y revisar las métricas relacionadas con los errores HTTP 500 y los registros duplicados.
- **Respuesta de la IA:** Recibí explicaciones sobre la interpretación de las métricas y la revisión del reporte generado.
- **Análisis crítico:** Los resultados deben corresponder a los datos de entrada y a las reglas de validación implementadas. También es necesario distinguir entre registros leídos, inválidos, duplicados y eventos únicos.
- **Solución final aplicada:** Ejecuté el programa, revisé los resultados impresos en consola y comprobé la generación del archivo `reports/summary.json`.

## Registro de Prompt #5: Refactorización mediante programación orientada a objetos

- **Fecha:** 2026-11-12
- **Módulo/Función:** `src/main.py`, `src/models/`, `src/parsers/` y `src/services/`.
- **Prompt enviado:** Solicité ayuda para transformar la estructura del proyecto TI-Metrics a programación orientada a objetos, implementar clases y aplicar conceptos como herencia, polimorfismo y encapsulamiento.
- **Respuesta de la IA:** Recibí orientación para crear una clase base `BaseLogParser`, implementar las clases `CSVLogParser` y `JSONLogParser`, desarrollar el modelo `LogEvent` y organizar las funcionalidades mediante clases de servicio.
- **Análisis crítico:** La refactorización permite distribuir mejor las responsabilidades y facilita el mantenimiento y las pruebas del programa. Sin embargo, fue necesario revisar cada clase y comprobar que los cambios no alteraran los resultados obtenidos en el primer hito.
- **Solución final aplicada:** Implementé las clases y servicios `EventService`, `GeoService`, `MetricsService` y `ReportService`. También modifiqué `main.py` para coordinar los componentes y desarrollé pruebas unitarias para comprobar su funcionamiento. Se verificó que se conservaran los resultados principales del Hito 1.

## Registro de Prompt #6: Elaboración del diagrama UML

- **Fecha:** 2026-11-12
- **Módulo/Función:** `docs/uml.md`.
- **Prompt enviado:** Solicité orientación para elaborar y corregir el diagrama UML del proyecto TI-Metrics, representando las clases, sus atributos, métodos, herencia y relaciones entre los servicios.
- **Respuesta de la IA:** Recibí orientación para utilizar Mermaid y representar la clase abstracta `BaseLogParser`, sus clases derivadas, el modelo `LogEvent` y los servicios del proyecto.
- **Análisis crítico:** El diagrama permite visualizar la arquitectura del programa y comprender cómo se relacionan sus componentes. Fue necesario revisar la visibilidad de los atributos y métodos para que la representación coincidiera con la implementación en Python.
- **Solución final aplicada:** Elaboré el diagrama UML en `docs/uml.md`, incorporando las relaciones de herencia entre los analizadores y las relaciones entre los servicios. Finalmente, comprobé su representación en la vista previa de PyCharm y lo incorporé al repositorio.

## Observaciones

Esta bitácora documenta el uso de la inteligencia artificial como herramienta de apoyo durante el desarrollo del proyecto TI-Metrics. Las respuestas recibidas fueron revisadas y utilizadas como orientación para comprender, implementar y mejorar el código. Las soluciones finales fueron comprobadas mediante la ejecución del programa y las pruebas realizadas.

La bitácora podrá actualizarse en los siguientes avances para registrar nuevas consultas, respuestas, análisis y modificaciones realizadas.