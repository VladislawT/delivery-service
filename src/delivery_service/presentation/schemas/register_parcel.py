from typing import Annotated

from pydantic import BaseModel, Field


class RegisterParcel(BaseModel):
    """
    Схема регистрации посылок
    """
    name: Annotated[
        str, Field(min_length=1, max_length=255, description="Имя посылки")
    ]
    weight: Annotated[float, Field(gt=0, description="Вес в килограммах")]
    parcel_type_id: Annotated[int, Field(gt=0, description="Тип id посылки")]
    price_usd: Annotated[float, Field(gt=0, description="Стоимость посылки в "
                                                        "USD")]


class RegisterParcelResponse(BaseModel):
    """
    Схема id посылок после успешной регистрации
    """
    parcel_id: str
