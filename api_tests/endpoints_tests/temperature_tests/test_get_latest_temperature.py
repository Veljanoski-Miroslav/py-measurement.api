from datetime import UTC, datetime, timedelta
from decimal import Decimal

from api_tests.endpoints_tests.temperature_tests.api_test_base import ApiTestBase
from modules.models.inside_temperature_measurement import InsideTemperatureMeasurement

class GetLatestTemperatureTests(ApiTestBase):
    endpoint = "/api/measurements/insidetemperature"
    latest_endpoint = f"{endpoint}/latest"

    async def test_should_return_not_found_when_no_measurements_exist(self):
        response = await self.client.get(self.latest_endpoint)

        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.content, b"")

    async def test_should_return_latest_measurement_when_multiple_measurements_exist(self):
        now = datetime.now(UTC)
        
        expected = InsideTemperatureMeasurement(
    deviceId = "test-device-1",
    type = "temperature",
    location = "inside",
    value = Decimal(22.5),
    unit = "°C",
    Timestamp = now,
)

        older = InsideTemperatureMeasurement(deviceId ="test-device-1", type = "temperature", location = "inside", value = Decimal(21.5), unit = "°C", Timestamp = now - timedelta(minutes=5))
        
        first = await self.client.post(self.endpoint, json=expected.model_dump(mode="json"))
        second = await self.client.post(self.endpoint, json=older.model_dump(mode="json"))
        self.assertEqual(first.status_code, 201)
        self.assertEqual(second.status_code, 201)

        response = await self.client.get(self.latest_endpoint)
        self.assertEqual(response.status_code, 200)

        measurement = response.json()
        self.assertEqual(measurement["deviceId"], expected.DeviceId)
        self.assertEqual(measurement["value"], expected.Value)
        self.assertEqual(measurement["unit"], expected.Unit)
        self.assertEqual(datetime.fromisoformat(measurement["timestamp"]), now)