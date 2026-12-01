import pytest

from delivery_service.application.ports.logger import ILogger
from delivery_service.application.ports.unit_of_work import IUnitOfWork
from delivery_service.application.ports.parcel_repository import (
    IParcelRepository,
)
from delivery_service.application.use_cases.get_user_parcels import (
    GetUserParcelsUseCase,
)


@pytest.mark.anyio
async def test_get_parcel(
    fake_uow: IUnitOfWork,
    fake_repo_parcel: type[IParcelRepository],
    fake_logger: ILogger,
) -> None:
    repo = fake_repo_parcel(fake_uow)
    parcel = repo.sample_parcel

    use_case = GetUserParcelsUseCase(
        uow=fake_uow,
        repository=fake_repo_parcel,
        logger=fake_logger,
    )

    result = await use_case(str(parcel.user_id))

    assert isinstance(result, list)
    assert len(result) == 1
    assert result[0].name == "TestParcel"