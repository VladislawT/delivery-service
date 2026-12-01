from delivery_service.application.ports.parcel_type_repository import (
    IParcelTypeRepository,
)
from delivery_service.domain.entities.parcel_type import ParcelType
from delivery_service.infrastructure.db.models.parcel_type import (
    ParcelTypeModel,
)
from delivery_service.infrastructure.db.repositories.repository import (
    SQLAlchemyRepository,
)


class ParcelTypeRepository(
    SQLAlchemyRepository[ParcelType, ParcelTypeModel], IParcelTypeRepository
):
    """
    Репозиторий SQLAlchemy для типов посылок.
    """

    _model_class: type[ParcelTypeModel] = ParcelTypeModel

    def _model_to_entity(self, model: ParcelTypeModel) -> ParcelType:
        """
        Отображает ORM-модель на сущность предметной области.
        """
        return ParcelType(
            id=model.id,
            name=model.name,
        )

    def _entity_to_model(self, entity: ParcelType) -> ParcelTypeModel:
        """
        Отображает сущность на ORM-модель.
        """
        return ParcelTypeModel(
            id=entity.id,
            name=entity.name,
        )
