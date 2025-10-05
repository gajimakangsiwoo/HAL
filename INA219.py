from dataclasses import dataclass

@dataclass
class INA219:
    bus: float = 0.0
    shunt: float = 0.0
    current: float = 0.0
    power: float = 0.0

    @classmethod
    def from_csv(cls, csv_str: str):
        try:
            bus, shunt, current, power = map(float,csv_str.split(','))
            return cls(bus, shunt, current, power)
        except ValueError:
            return cls()