"""
Исключения уровня предметной области.
"""


class DomainError(Exception):
    """Базовый класс для ошибок предметной области."""

    pass


class InvalidWeight(DomainError):
    """Вызывается, когда вес посылки некорректен."""

    pass


class InvalidParcelId(DomainError):
    """Вызывается, когда идентификатор посылки недействителен."""

    pass


class InvalidUserId(DomainError):
    """Вызывается, когда идентификатор пользователя недействителен."""

    pass


class InvalidMoney(DomainError):
    """Вызывается, когда денежное значение или валюта недействительны."""

    pass


class InvalidExchangeRate(DomainError):
    """Вызывается, когда курс обмена равен нулю или отрицательный."""

    pass


class DeliveryPriceAlreadySet(DomainError):
    """Вызывается при повторной попытке установить стоимость доставки."""

    pass
