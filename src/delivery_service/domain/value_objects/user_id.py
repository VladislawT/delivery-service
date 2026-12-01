import uuid
from dataclasses import dataclass

from delivery_service.domain.exceptions import InvalidUserId


@dataclass(frozen=True)
class UserId:
    """
    Уникальный идентификатор пользователя.
    """

    value: uuid.UUID

    def __post_init__(self) -> None:
        """
        Проверяет является ли значение UUID.
        """
        if not isinstance(self.value, uuid.UUID):
            raise InvalidUserId(f"Ожидался UUID, получено: {type(self.value).__name__}")

    @staticmethod
    def new() -> "UserId":
        """
        Генерирует новый UserId.
        """
        return UserId(uuid.uuid4())

    @staticmethod
    def from_str(value: str) -> "UserId":
        """
        Разбирает UserId из строки.
        """
        try:
            return UserId(uuid.UUID(value))
        except ValueError:
            raise InvalidUserId(f"Не удалось разобрать {value} как UUID")

    def __str__(self) -> str:
        """
        Возвращает UUID в виде строки.
        """
        return str(self.value)
