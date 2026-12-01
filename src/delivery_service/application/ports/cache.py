from typing import Any

from typing_extensions import Protocol


class ICache(Protocol):
    """
    Интерфейс кэша для записи и получения данных.
    """

    async def set(self, key: str, value: Any, ttl: int) -> Any | None:
        """
        Устанавлисвает значение со временем жизни.
        """
        ...

    async def get(self, key: str) -> Any | None:
        """
        Получает значение по ключу.
        """
        ...
