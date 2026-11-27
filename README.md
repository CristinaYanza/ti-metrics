# TI-Metrics: Engine de Analítica de Logs

**Asignatura:** Programación II  
**Estudiante:** Jennyfer Yanza  
**Carrera:** Ingeniería en Tecnologías de la Información

## Cuadro de Logros y Badges

| Badge | Estado | Hito Asociado |
| :--- | :---: | :--- |
| Data Wrangler | En revisión | Hito 1: Persistencia y APIs |
| OOP Architect | En revisión | Hito 2: Arquitectura POO |
| PyTest Guardian | Bloqueado | Hito 3: Cobertura superior al 80 % |
| AI Auditor | Bloqueado | Hito 3: PROMPTS.md y TDD |
| Git Flow Master | Bloqueado | Transversal: Commits semánticos |

## 1. Descripción del proyecto

TI-Metrics es un proyecto desarrollado en Python para analizar registros de eventos de infraestructura tecnológica. Permite leer archivos CSV y JSON, validar registros, identificar duplicados y calcular métricas relacionadas con errores HTTP 500.

Además, consulta información geográfica aproximada de direcciones IP mediante una API y genera reportes en formato JSON.

En el segundo hito, el proyecto fue refactorizado mediante programación orientada a objetos, incorporando clases, herencia, polimorfismo y encapsulamiento para mejorar la organización y el mantenimiento del código.

## 2. Objetivos

- Leer archivos CSV y JSON.
- Validar registros e identificar datos inválidos.
- Detectar registros duplicados.
- Representar los eventos mediante una clase.
- Aplicar herencia y polimorfismo en los analizadores de archivos.
- Implementar encapsulamiento mediante atributos protegidos y propiedades.
- Calcular la cantidad y el porcentaje de errores HTTP 500.
- Identificar las direcciones IP con más errores.
- Consultar información geográfica aproximada mediante una API.
- Generar reportes en formato JSON.
- Verificar el funcionamiento mediante pruebas unitarias.

## 3. Tecnologías utilizadas

- Python 3
- Programación orientada a objetos
- Archivos CSV y JSON
- Biblioteca `requests`
- `collections.Counter`
- API IP-API
- Git y GitHub
- PyCharm
- Pytest

## 4. Estructura del proyecto

```text
ti-metrics/
├── data/
│   ├── logs.csv
│   └── events.json
├── docs/
│   └── uml.md
├── reports/
│   └── summary.json
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── log_event.py
│   ├── parsers/
│   │   ├── __init__.py
│   │   ├── base_parser.py
│   │   ├── csv_parser.py
│   │   └── json_parser.py
│   ├── services/
│   │   ├── __init__.py
│   │   ├── event_service.py
│   │   ├── geo_service.py
│   │   ├── metrics_service.py
│   │   └── report_service.py
│   └── utils/
│       └── __init__.py
├── tests/
│   ├── __init__.py
│   ├── test_event_service.py
│   ├── test_geo_service.py
│   ├── test_log_event.py
│   ├── test_metrics_service.py
│   ├── test_parsers.py
│   └── test_report_service.py
├── PROMPTS.md
├── README.md
├── requirements.txt
└── .gitignore
```

## 5. Instalación y ejecución

Para instalar las dependencias, ejecutar desde la carpeta principal del proyecto:

```bash
python -m pip install -r requirements.txt
```

Para ejecutar el programa:

```bash
python -m src.main
```

Para ejecutar las pruebas unitarias:

```bash
python -m pytest -v
```

## 6. Resultados de ejecución

En una ejecución de prueba se obtuvieron los siguientes resultados:

| Indicador | Resultado |
| :--- | ---: |
| Registros leídos del CSV | 8 |
| Registros leídos del JSON | 4 |
| Registros inválidos | 0 |
| Registros duplicados | 1 |
| Eventos válidos y únicos | 11 |
| Errores HTTP 500 | 5 |
| Porcentaje de errores HTTP 500 | 45,45 % |

Estos resultados corresponden a los archivos procesados durante esa ejecución. Los valores pueden cambiar si se modifican los datos de entrada.

El reporte se guarda en `reports/summary.json`.

## 7. API utilizada

El proyecto utiliza IP-API para consultar información geográfica aproximada de las direcciones IP.

Página del servicio: [IP-API](http://ip-api.com/)

La disponibilidad de las consultas depende del servicio externo. La ubicación obtenida es aproximada.

## 8. Pruebas unitarias

Se implementaron pruebas unitarias con Pytest para verificar el funcionamiento de los diferentes componentes del proyecto.

Los archivos de pruebas incluyen:

- `test_event_service.py`
- `test_geo_service.py`
- `test_log_event.py`
- `test_metrics_service.py`
- `test_parsers.py`
- `test_report_service.py`

En la última ejecución se obtuvieron **18 pruebas aprobadas**.

La cobertura de código todavía debe comprobarse para determinar si cumple el porcentaje solicitado para el badge PyTest Guardian.

## 9. Bitácora de inteligencia artificial

El archivo `PROMPTS.md` documenta el uso de herramientas de inteligencia artificial durante el desarrollo. Incluye las consultas realizadas, las respuestas recibidas, el análisis crítico y las soluciones aplicadas.

## 10. Control de versiones

El proyecto utiliza Git para registrar los cambios y GitHub para mantener el repositorio remoto.

Los commits siguen los prefijos semánticos establecidos en la guía de Programación II:

- `feat:` agregar funcionalidades.
- `fix:` corregir errores.
- `refactor:` reorganizar el código sin cambiar su comportamiento.
- `docs:` actualizar documentación.
- `test:` agregar o modificar pruebas.

Repositorio del proyecto: [CristinaYanza/ti-metrics](https://github.com/CristinaYanza/ti-metrics)

## 11. Estado del proyecto

El proyecto cuenta con las funcionalidades del primer hito y una refactorización orientada a objetos correspondiente al segundo hito.

Se mantiene la lectura de archivos CSV y JSON, la validación y deduplicación de registros, el cálculo de métricas, las consultas geográficas y la generación de reportes.

Además, se incorporaron clases para organizar las responsabilidades del programa y pruebas unitarias para verificar su funcionamiento.

Los siguientes avances permitirán continuar con los requisitos de cobertura de pruebas, auditoría de código y demás criterios establecidos por la asignatura.