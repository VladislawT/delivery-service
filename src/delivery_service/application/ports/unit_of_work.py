from types import TracebackType
from typing import Protocol


class IUnitOfWork(Protocol):
    """
    Интерфейс для управления транзакциями.
    """

    async def __aenter__(self) -> "IUnitOfWork":
        """
        Открывает контекст единицы работы.
        """
        ...

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> None:
        """
        Завершает единицу работы: фиксирует изменения или откатывает при ошибке.
        """
        ...

    async def commit(self) -> None:
        """
        Фиксирует все изменения.
        """
        ...

    async def rollback(self) -> None:
        """
        Откатывает все изменения.
        """
        ...
