import pytest

from delivery_service.domain.exceptions import InvalidMoney
from delivery_service.domain.value_objects.enums import Currency
from delivery_service.domain.value_objects.money import Money


def test_money_create() -> None:
    money_usd = Money(10, Currency("USD"))
    assert money_usd.value == 10
    assert money_usd.currency is Currency.USD


def test_money_negative_value() -> None:
    with pytest.raises(InvalidMoney) as exc_info:
        Money(value=-10, currency=Currency.USD)
    assert "Денежное значение не может быть отрицательным" in str(exc_info.value)
