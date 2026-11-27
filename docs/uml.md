# Diagrama UML – TI-Metrics

El siguiente diagrama representa la estructura orientada a objetos del proyecto TI-Metrics, incluyendo la herencia, el encapsulamiento, el polimorfismo y las relaciones entre las clases y servicios.

```mermaid
classDiagram

    class BaseLogParser {
        <<abstract>>
        #Path _ruta
        +__init__(ruta)
        +ruta Path
        +leer() : list*
    }

    class CSVLogParser {
        +leer() : list
    }

    class JSONLogParser {
        +leer() : list
    }

    BaseLogParser <|-- CSVLogParser
    BaseLogParser <|-- JSONLogParser

    class LogEvent {
        #str _timestamp
        #str _ip
        #int _status_code
        #float _cpu
        #float _memory
        +timestamp str
        +ip str
        +status_code int
        +cpu float
        +memory float
        +__init__(timestamp, ip, status_code, cpu, memory)
        +to_dict() : dict
        +__repr__() : str
    }

    class EventService {
        +normalizar_evento(evento) : LogEvent
        +filtrar_y_deduplicar(eventos) : tuple
    }

    class GeoService {
        #float _timeout
        #float _pausa
        +__init__(timeout, pausa)
        +consultar_ip(ip) : dict
        +consultar_ips(ips) : list
    }

    class MetricsService {
        +calcular_metricas(eventos) : dict
        #_obtener_valor(evento, atributo)$
    }

    class ReportService {
        #MetricsService _metrics_service
        +__init__(metrics_service)
        +guardar_reporte(...) : Path
    }

    EventService ..> LogEvent : crea y valida
    ReportService --> MetricsService : utiliza

    note for BaseLogParser "Clase abstracta"
    note for EventService "Valida y elimina duplicados"
    note for GeoService "Consulta la API de geolocalización"
    note for MetricsService "Calcula las métricas"
    note for ReportService "Genera el reporte JSON"
```

**Relaciones principales:**

- `CSVLogParser` y `JSONLogParser` heredan de `BaseLogParser`.
- `EventService` crea y valida objetos `LogEvent`.
- `ReportService` utiliza `MetricsService`.
- `GeoService` consulta la API de geolocalización.