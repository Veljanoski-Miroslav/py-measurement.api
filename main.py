
from fastapi import FastAPI, Request, Response
from fastapi.exceptions import RequestValidationError
from modules.endpoints.inside_temperature_endpoint import router

from modules.services.inside_temperature_services import InsideTemperatureService


async def bad_request(request: Request, exc: RequestValidationError) -> Response:
    return Response(status_code=400)


def create_app() -> FastAPI:
    app = FastAPI(title="/api/measurements/inside temperature")
    app.state.measurement_service = InsideTemperatureService()
    app.add_exception_handler(RequestValidationError, bad_request)
    app.include_router(router)
    return app
