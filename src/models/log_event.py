class LogEvent:

    def __init__(self, timestamp, ip, status_code, cpu, memory):
        self._timestamp = str(timestamp).strip()
        self._ip = str(ip).strip()
        self._status_code = int(status_code)
        self._cpu = float(cpu)
        self._memory = float(memory)

    @property
    def timestamp(self):
        return self._timestamp

    @property
    def ip(self):
        return self._ip

    @property
    def status_code(self):
        return self._status_code

    @property
    def cpu(self):
        return self._cpu

    @property
    def memory(self):
        return self._memory

    def to_dict(self):
        return {
            "timestamp": self.timestamp,
            "ip": self.ip,
            "status_code": self.status_code,
            "cpu": self.cpu,
            "memory": self.memory
        }

    def __repr__(self):
        return f"LogEvent(ip={self.ip}, status_code={self.status_code})"