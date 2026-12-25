from modules.models.inside_temperature_measurement import InsideTemperatureMeasurement


class InsideTemperatureRepository:
    def __init__(self) -> None:
        self._measurements: list[InsideTemperatureMeasurement] = []

    def Add(self, measurement: InsideTemperatureMeasurement) -> None:
        self._measurements.append(measurement)

    def GetAll(self) -> list[InsideTemperatureMeasurement]:
        return self._measurements

    def GetLatest(self) -> InsideTemperatureMeasurement | None:
        return max(self._measurements, key=lambda m: m.Timestamp, default=None)
