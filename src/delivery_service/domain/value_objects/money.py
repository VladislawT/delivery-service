from dataclasses import dataclass

from delivery_service.domain.exceptions import InvalidMoney
from delivery_service.domain.value_objects.enums import Currency
from delivery_service.domain.value_objects.exchange_rate import ExchangeRate


@dataclass(frozen=True)
class Money:
    """
    Представляет деньги со значением и валютой.
    """

    value: float
    currency: Currency

    def __post_init__(self) -> None:
        """
        Проверяет, что значение неотрицательное.
        """
        if self.value < 0:
            raise InvalidMoney("Денежное значение не может быть отрицательным")

    def __add__(self, other: "Money") -> "Money":
        """
        Складывает две суммы в одной валюте.
        """
        if self.currency is not other.currency:
            raise InvalidMoney("Нельзя складывать деньги в разных валютах")
        return Money(self.value + other.value, currency=self.currency)

    def to_currency(self, exchange_rate: "ExchangeRate") -> "Money":
        """
        Переводит деньги в другую валюту по курсу обмена.
        """
        if self.currency != exchange_rate.from_currency:
            raise InvalidMoney(
                f"Нельзя перевести деньги из {self.currency} по курсу из"
                f" {exchange_rate.from_currency}"
            )
        new_value = self.value * exchange_rate.value
        return Money(new_value, exchange_rate.to_currency)

    def __str__(self) -> str:
        """
        Возвращает деньги в формате отформатированной строки.
        """
        return f"{self.value:.2f} {self.currency}"
