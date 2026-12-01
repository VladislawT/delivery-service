import pytest

from delivery_service.application.exceptions import ParcelNotFoundError
from delivery_service.application.ports.logger import ILogger
from delivery_service.application.ports.unit_of_work import IUnitOfWork
from delivery_service.application.ports.parcel_repository import (
    IParcelRepository,
)
from delivery_service.application.use_cases.get_parcel import GetParcelUseCase
from delivery_service.domain.entities.parcel import Parcel
from delivery_service.domain.value_objects.user_id import UserId


@pytest.mark.anyio
async def test_owner_receives_parcel(
    fake_uow: IUnitOfWork,
    fake_repo_parcel: type[IParcelRepository],
    fake_logger: ILogger,
) -> None:
    repo = fake_repo_parcel(fake_uow)
    parcel = repo.sample_parcel

    use_case = GetParcelUseCase(
        uow=fake_uow,
        repository=fake_repo_parcel,
        logger=fake_logger,
    )

    result = await use_case(str(parcel.id), str(parcel.user_id))

    assert isinstance(result, Parcel)
    assert result.id == parcel.id
    assert result.name == "TestParcel"


@pytest.mark.anyio
async def test_foreign_user_gets_not_found(
    fake_uow: IUnitOfWork,
    fake_repo_parcel: type[IParcelRepository],
    fake_logger: ILogger,
) -> None:
    repo = fake_repo_parcel(fake_uow)
    parcel = repo.sample_parcel
    other_user_id = str(UserId.new())

    use_case = GetParcelUseCase(
        uow=fake_uow,
        repository=fake_repo_parcel,
        logger=fake_logger,
    )

    with pytest.raises(ParcelNotFoundError):
        await use_case(str(parcel.id), other_user_id)
