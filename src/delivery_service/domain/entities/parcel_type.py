from dataclasses import dataclass


@dataclass
class ParcelType:
    """
    Сущность типа посылки.
    """

    id: int
    name: str | None = None
