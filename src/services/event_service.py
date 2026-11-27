from src.models.log_event import LogEvent


class EventService:

    def normalizar_evento(self, evento):
        try:
            campos = ["timestamp", "ip", "status_code", "cpu", "memory"]

            if not isinstance(evento, dict) or any(
                campo not in evento for campo in campos
            ):
                return None

            if evento["timestamp"] is None or not str(evento["timestamp"]).strip():
                return None

            if evento["ip"] is None or not str(evento["ip"]).strip():
                return None

            objeto = LogEvent(**evento)

            if not 100 <= objeto.status_code <= 599:
                return None

            if not 0 <= objeto.cpu <= 100:
                return None

            if not 0 <= objeto.memory <= 100:
                return None

            return objeto

        except (ValueError, TypeError, OverflowError):
            return None

    def filtrar_y_deduplicar(self, eventos):
        vistos = set()
        unicos = []
        invalidos = 0
        duplicados = 0

        for evento in eventos:
            objeto = self.normalizar_evento(evento)

            if objeto is None:
                invalidos += 1
                continue

            clave = tuple(objeto.to_dict().values())

            if clave in vistos:
                duplicados += 1
            else:
                vistos.add(clave)
                unicos.append(objeto)

        return unicos, invalidos, duplicados