from delivery_service.application.exceptions import (
    ApplicationError,
    DatabaseException,
)
from delivery_service.application.ports.logger import ILogger
from delivery_service.application.ports.unit_of_work import IUnitOfWork
from delivery_service.application.ports.parcel_type_repository import (
    IParcelTypeRepository,
)
from delivery_service.domain.entities.parcel_type import ParcelType


class GetParcelTypesUseCase:
    """
    Сценарий использования для получения всех типов посылок.
    """

    def __init__(
        self,
        uow: IUnitOfWork,
        repository: type[IParcelTypeRepository],
        logger: ILogger,
    ):
        self._repository: type[IParcelTypeRepository] = repository
        self._uow: IUnitOfWork = uow
        self._logger = logger

    async def __call__(self) -> list[ParcelType]:
        """
        Возвращает список всех типов посылок из репозитория.
        """
        try:
            self._logger.info("Запрошен список типов посылок")
            async with self._uow as uow:
                repository = self._repository(uow)
                result: list[ParcelType] = await repository.find_all()
            return result
        except DatabaseException as e:
            self._logger.error(f"Не удалось получить типы посылок: {e}")
            raise ApplicationError("Не удалось получить типы посылок")
