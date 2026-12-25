from typing import Annotated

from fastapi import APIRouter, Depends, Request, Response

from modules.models.inside_temperature_measurement import InsideTemperatureMeasurement
from modules.services.inside_temperature_services import InsideTemperatureService

router = APIRouter(prefix="/api/measurements/insidetemperature")


async def get_service(request: Request) -> InsideTemperatureService:
    return request.app.state.measurement_service


Service = Annotated[InsideTemperatureService, Depends(get_service)]


@router.post("", status_code=201, response_class=Response)
async def add_temperature_measurement(measurement: InsideTemperatureMeasurement, service: Service) -> Response:
    status = service.add_temperature_measurement(measurement)
    return Response(status_code=201 if status == 201 else 400)


@router.get("")
async def get_temperature_history(service: Service) -> list[InsideTemperatureMeasurement]:
    return service.get_temperature_history()


@router.get("/latest", response_model=InsideTemperatureMeasurement, responses={404: {"description": "Not found"}})
async def get_latest_temperature(service: Service) -> InsideTemperatureMeasurement | Response:
    status, latest = service.get_latest_temperature()
    if status != 200 or latest is None:
        return Response(status_code=404)
    return latest