from dataclasses import dataclass

from delivery_service.domain.entities.parcel_type import ParcelType
from delivery_service.domain.exceptions import (DeliveryPriceAlreadySet,
                                                DomainError)
from delivery_service.domain.value_objects.money import Money
from delivery_service.domain.value_objects.parcel_id import ParcelId
from delivery_service.domain.value_objects.parcel_weight import ParcelWeight
from delivery_service.domain.value_objects.user_id import UserId


@dataclass
class Parcel:
    """
    Сущность посылки.
    """

    id: ParcelId
    user_id: UserId
    name: str
    parcel_type: ParcelType
    weight: ParcelWeight
    price: Money
    delivery_price: Money | None = None

    def __post_init__(self) -> None:
        if not self.name or not self.name.strip():
            raise DomainError("Название посылки не может быть пустым")
        if len(self.name) > 255:
            raise DomainError(
                "Название посылки не должно превышать 255 символов")

    def set_delivery_price(self, price: Money) -> None:
        """
        Устанавливает стоимость доставки.
        """
        if self.delivery_price is not None:
            raise DeliveryPriceAlreadySet("Стоимость доставки уже установлена")
        self.delivery_price = price
