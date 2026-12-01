from typing import Protocol

from delivery_service.application.ports.repository import IRepository
from delivery_service.domain.entities.parcel_type import ParcelType


class IParcelTypeRepository(IRepository[ParcelType], Protocol):
    """
    Интерфейс репозитория для типов посылок.
    """
    ...
