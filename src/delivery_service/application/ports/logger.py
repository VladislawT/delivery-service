from typing import Protocol


class ILogger(Protocol):
    """
    Интерфейс для ведения лога.
    """

    def debug(self, msg: str) -> None:
        """Записать сообщение уровня debug."""
        ...

    def info(self, msg: str) -> None:
        """Записать сообщение уровня info."""
        ...

    def warning(self, msg: str) -> None:
        """Записать сообщение уровня warning."""
        ...

    def error(self, msg: str) -> None:
        """Записать сообщение уровня error."""
        ...
