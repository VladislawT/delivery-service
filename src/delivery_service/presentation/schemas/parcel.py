from typing import Annotated, Optional

from pydantic import BaseModel, Field


class ParcelResponse(BaseModel):
    """
    Схема ответа для посылки с указанием цены.
    """
    id: Annotated[str, Field(description="id посылки")]
    name: Annotated[str, Field(description="Название посылки")]
    weight: Annotated[float, Field(description="Вес в килограммах")]
    parcel_type: Annotated[
        str,
        Field(description="Тип посылки"),
    ]
    price_usd: Annotated[float, Field(description="Стоимость посылки в USD")]
    delivery_price_rub: Annotated[
        Optional[float],
        Field(
            description="Стоимость доставки в RUB или null, если ещё не рассчитана"
        ),
    ]
