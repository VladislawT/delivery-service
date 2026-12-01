import uuid
from dataclasses import dataclass

from delivery_service.domain.exceptions import InvalidParcelId


@dataclass(frozen=True)
class ParcelId:
    """
    Уникальный идентификатор посылки.
    """

    value: uuid.UUID

    def __post_init__(self) -> None:
        """
        Проверяет является ли значение UUID.
        """
        if not isinstance(self.value, uuid.UUID):
            raise InvalidParcelId(
                f"Ожидался UUID, получено: {type(self.value).__name__}"
            )

    @staticmethod
    def new() -> "ParcelId":
        """
        Генерирует новый ParcelId.
        """
        return ParcelId(uuid.uuid4())

    @staticmethod
    def from_str(value: str) -> "ParcelId":
        """
        Создаёт ParcelId из строки.
        """
        return ParcelId(uuid.UUID(value))

    def __str__(self) -> str:
        """
        Возвращает UUID в виде строки.
        """
        return str(self.value)
