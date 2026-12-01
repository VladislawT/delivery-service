from typing import Any, Protocol

from delivery_service.application.ports.repository import IRepository
from delivery_service.domain.entities.parcel import Parcel


class IParcelRepository(IRepository[Parcel], Protocol):
    """
    Интерфейс репозитория для посылок.
    """

    async def find_all_by_filters(self, **filter_by: Any) -> list[Parcel]:
        """
        Возвращает посылки, соответствующие заданным фильтрам.
        """
        ...
