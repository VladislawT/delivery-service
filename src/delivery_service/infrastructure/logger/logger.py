import logging

from delivery_service.application.ports.logger import ILogger


class Logger(ILogger):
    """
    Логгер. Поддерживает добавление пользовательских обработчиков.
    """

    def __init__(self, name: str, level: int = logging.INFO):
        """
        Создаёт экземпляр логгера с указанным именем и уровнем.
        """
        self._logger = logging.getLogger(name)
        self._logger.setLevel(level)
        self._logger.propagate = False

    def add_handler(self, handler: logging.Handler) -> None:
        """
        Добавляет обработчик к логгеру.
        """
        self._logger.addHandler(handler)

    def debug(self, msg: str) -> None:
        """Записать сообщение уровня debug."""
        self._logger.debug(msg)

    def info(self, msg: str) -> None:
        """Записать сообщение уровня info."""
        self._logger.info(msg)

    def warning(self, msg: str) -> None:
        """Записать сообщение уровня warning."""
        self._logger.warning(msg)

    def error(self, msg: str) -> None:
        """Записать сообщение уровня error."""
        self._logger.error(msg)
