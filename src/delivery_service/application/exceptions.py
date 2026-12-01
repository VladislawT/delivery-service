"""
Исключения уровня приложения.
"""


class ApplicationError(Exception):
    """Базовый класс для ошибок приложения."""

    pass


class ParcelNotFoundError(ApplicationError):
    """Вызывается, когда посылка не найдена."""

    pass


class ExchangeRateNotAvailableError(ApplicationError):
    """Вызывается, когда не удаётся получить курс обмена."""

    pass


class CacheError(ApplicationError):
    """Вызывается, когда операция с кэшем завершается ошибкой."""

    pass


class DatabaseException(ApplicationError):
    """Общая ошибка доступа к базе данных."""

    pass


class DatabaseOperationException(DatabaseException):
    """Вызывается, когда операция с базой данных завершается ошибкой."""

    pass


class SessionNotProvidedException(DatabaseException):
    """Вызывается, когда сессия отсутствует в контексте."""

    pass


class MessageQueueError(ApplicationError):
    """Вызывается, когда операция с очередью сообщений завершается ошибкой."""

    pass
