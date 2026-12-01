from delivery_service.application.exceptions import (DatabaseException,
                                                     ApplicationError, )
from delivery_service.application.ports.exchange_rate import IExchangeRate
from delivery_service.application.ports.logger import ILogger
from delivery_service.application.ports.unit_of_work import IUnitOfWork
from delivery_service.application.ports.parcel_repository import (
    IParcelRepository,
)
from delivery_service.domain.entities.parcel import Parcel
from delivery_service.domain.interfaces.delivery_price_calculator import (
    IDeliveryPriceCalculator,
)
from delivery_service.domain.value_objects.enums import Currency
from delivery_service.domain.value_objects.parcel_id import ParcelId


class RegisterParcelUseCase:
    """
    Сценарий использования для регистрации посылки и расчёта стоимости доставки.
    """

    def __init__(
        self,
        uow: IUnitOfWork,
        repository: type[IParcelRepository],
        rate_provider: IExchangeRate,
        price_calculator: IDeliveryPriceCalculator,
        logger: ILogger,
    ):
        self._repository: type[IParcelRepository] = repository
        self._uow: IUnitOfWork = uow
        self._rate_provider: IExchangeRate = rate_provider
        self._price_calculator: IDeliveryPriceCalculator = price_calculator
        self._logger = logger

    async def __call__(self, parcel: Parcel) -> ParcelId:
        """
        Рассчитывает стоимость доставки и сохраняет посылку в базе данных.
        """
        try:
            self._logger.info(
                f"Расчёт стоимости доставки для посылки: {parcel.id}"
            )
            exchange_rate = await self._rate_provider.get_rate(
                Currency.USD, Currency.RUB
            )
            delivery_price = self._price_calculator.calculate(
                parcel, exchange_rate
            )
            parcel.set_delivery_price(delivery_price)
        except Exception as e:
            self._logger.error(
                f"Не удалось рассчитать стоимость доставки посылки: {e}"
            )

        try:
            async with self._uow as uow:
                repository = self._repository(uow)
                result = await repository.add(parcel)
                self._logger.info(
                    f"Посылка с id {parcel.id} успешно зарегистрирована."
                )
            return result.id
        except DatabaseException as e:
            self._logger.error(f"Не удалось зарегистрировать посылку: {e}")
            raise ApplicationError(
                f"Не удалось зарегистрировать посылку: {parcel.id}") from e