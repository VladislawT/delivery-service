from typing import Any, Generic, Protocol, TypeVar

from delivery_service.application.ports.unit_of_work import IUnitOfWork

T = TypeVar("T")


class IRepository(Protocol, Generic[T]):
    """
    Общий асинхронный интерфейс репозитория для базовых операций.
    """

    def __init__(self, uow: IUnitOfWork) -> None:
        """
        Инициализирует репозиторий.
        """
        ...

    async def add(self, entity: T) -> T | None:
        """
        Добавляет сущность в хранилище.
        """
        ...

    async def get_by_id(self, id: int) -> T | None:
        """
        Возвращает сущность по id или None.
        """
        ...

    async def find_all(self, **filter_by: Any) -> list[T]:
        """
        Возвращает список сущностей, соответствующих фильтрам
        """
        ...
