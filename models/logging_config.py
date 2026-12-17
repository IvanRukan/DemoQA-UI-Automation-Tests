from dataclasses import dataclass

@dataclass
class LoggingConfig:
    level: str
    format: str
    file: str