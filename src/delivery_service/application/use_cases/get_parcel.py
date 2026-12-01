from delivery_service.application.exceptions import (
    ApplicationError,
    DatabaseException,
    ParcelNotFoundError,
)
from delivery_service.application.ports.logger import ILogger
from delivery_service.application.ports.unit_of_work import IUnitOfWork
from delivery_service.application.ports.parcel_repository import (
    IParcelRepository,
)
from delivery_service.domain.entities.parcel import Parcel
from delivery_service.domain.value_objects.user_id import UserId


class GetParcelUseCase:
    """
    Сценарий использования для получения посылки по id.
    Возвращает посылку только её владельцу.
    """

    def __init__(
        self,
        uow: IUnitOfWork,
        repository: type[IParcelRepository],
        logger: ILogger,
    ):
        self._repository: type[IParcelRepository] = repository
        self._uow: IUnitOfWork = uow
        self._logger = logger

    async def __call__(self, parcel_id: str, user_id: str) -> Parcel:
        """
        Возвращает посылку по id, если она принадлежит пользователю.
        """
        try:
            self._logger.info(f"Запрошена посылка {parcel_id} пользователем {user_id}")
            repository = self._repository(self._uow)
            result = await repository.get_by_id(parcel_id)
        except DatabaseException as e:
            self._logger.error(f"Не удалось получить посылку {parcel_id}: {e}")
            raise ApplicationError("Не удалось получить посылку")

        if result is None:
            raise ParcelNotFoundError(f"Посылка с id {parcel_id} не найдена")

        if result.user_id != UserId.from_str(user_id):
            self._logger.warning(
                f"Пользователь {user_id} попытался получить чужую посылку "
                f"{parcel_id} (владелец: {result.user_id})")
            raise ParcelNotFoundError(f"Посылка с id {parcel_id} не найдена")

        return result
