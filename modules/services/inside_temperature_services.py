from modules.models.inside_temperature_measurement import InsideTemperatureMeasurement


class InsideTemperatureService:
    def __init__(self) -> None:
        self._measurements: list[InsideTemperatureMeasurement] = []

    def add_temperature_measurement(self, measurement: InsideTemperatureMeasurement) -> int:
        self._measurements.append(measurement)
        return 201

    def get_temperature_history(self) -> list[InsideTemperatureMeasurement]:
        return self._measurements.copy()

    def get_latest_temperature(self) -> tuple[int, InsideTemperatureMeasurement | None]:
        if not self._measurements:
            return 404, None

        latest = max(reversed(self._measurements ), key=lambda m: m.Timestamp)
        return 200, latest