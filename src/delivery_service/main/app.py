from fastapi import FastAPI

from delivery_service.application.exceptions import ApplicationError
from delivery_service.application.ports.logger import ILogger
from delivery_service.infrastructure.logger.factory import LoggerFactory
from delivery_service.presentation.exceptions import app_error_handler
from delivery_service.presentation.routes.parcels import (
    router as parcel_router,
)


def create_app() -> FastAPI:
    """
    Создает приложение FastAPI.
    """
    app = FastAPI()

    logger: ILogger = LoggerFactory().get_logger()
    app.state.logger = logger

    app.include_router(parcel_router)

    app.add_exception_handler(ApplicationError, app_error_handler)

    return app


app = create_app()
