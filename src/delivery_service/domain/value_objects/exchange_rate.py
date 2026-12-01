from dataclasses import dataclass

from delivery_service.domain.exceptions import InvalidExchangeRate
from delivery_service.domain.value_objects.enums import Currency


@dataclass(frozen=True)
class ExchangeRate:
    """
    Курс обмена между валютами.
    """

    value: float
    from_currency: Currency
    to_currency: Currency

    def __post_init__(self) -> None:
        if self.value < 0:
            raise InvalidExchangeRate(
                "Значение курса обмена не может быть отрицательным")
        if self.value == 0:
            raise InvalidExchangeRate(
                "Значение курса обмена не может быть нулевым")
