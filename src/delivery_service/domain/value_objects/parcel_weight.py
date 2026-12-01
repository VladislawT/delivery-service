from dataclasses import dataclass

from delivery_service.domain.exceptions import InvalidWeight

MAX_WEIGHT_KG = 1000

@dataclass(frozen=True)
class ParcelWeight:
    """
    Вес посылки в кг.
    """

    value: float

    def __post_init__(self) -> None:
        """
        Проверяет является ли число положительным.
        """
        if self.value <= 0:
            raise InvalidWeight("Вес посылки должен быть положительным")
        if self.value > MAX_WEIGHT_KG:
            raise InvalidWeight(
                f"Вес посылки не может превышать {MAX_WEIGHT_KG} кг")