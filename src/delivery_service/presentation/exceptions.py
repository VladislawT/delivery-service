from fastapi import Request, status
from fastapi.responses import JSONResponse

from delivery_service.application.exceptions import (
    ApplicationError,
    CacheError,
    ExchangeRateNotAvailableError,
    MessageQueueError,
    ParcelNotFoundError,
)


async def app_error_handler(
    request: Request, exc: ApplicationError
) -> JSONResponse:
    """
    Сопоставляет ошибки приложения с HTTP-кодами статуса и форматом ответа.
    """
    if isinstance(exc, ParcelNotFoundError):
        http_status = status.HTTP_404_NOT_FOUND
    elif isinstance(exc, ExchangeRateNotAvailableError):
        http_status = status.HTTP_503_SERVICE_UNAVAILABLE
    elif isinstance(exc, CacheError):
        http_status = status.HTTP_503_SERVICE_UNAVAILABLE
    elif isinstance(exc, MessageQueueError):
        http_status = status.HTTP_503_SERVICE_UNAVAILABLE
    elif isinstance(exc, ApplicationError):
        http_status = status.HTTP_503_SERVICE_UNAVAILABLE
    else:
        http_status = status.HTTP_500_INTERNAL_SERVER_ERROR

    return JSONResponse(
        status_code=http_status,
        content={
            "detail": [
                {
                    "msg": str(exc),
                    "type": exc.__class__.__name__,
                }
            ]
        },
    )
