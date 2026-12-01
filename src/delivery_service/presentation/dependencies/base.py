from collections.abc import AsyncIterator

from fastapi import Request

from delivery_service.application.ports.logger import ILogger
from delivery_service.application.ports.unit_of_work import IUnitOfWork
from delivery_service.infrastructure.db.unit_of_work import (
    SQLAlchemyUnitOfWork,
)


async def get_uow() -> AsyncIterator[IUnitOfWork]:
    async with SQLAlchemyUnitOfWork() as uow:
        yield uow


def get_logger_from_app(request: Request) -> ILogger:
    """
    Получить логгер приложения.
    """
    return request.app.state.logger
