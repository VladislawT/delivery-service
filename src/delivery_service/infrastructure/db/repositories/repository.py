from abc import ABC, abstractmethod
from typing import Any, Generic, TypeVar

from sqlalchemy import ScalarResult
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.sql import select

from delivery_service.application.exceptions import SessionNotProvidedException
from delivery_service.application.ports.repository import IRepository
from delivery_service.infrastructure.db.database import Base
from delivery_service.infrastructure.db.unit_of_work import (
    SQLAlchemyUnitOfWork,
)

TEntity = TypeVar("TEntity")
TModel = TypeVar("TModel", bound=Base)


class SQLAlchemyRepository(
    ABC, IRepository[TEntity], Generic[TEntity, TModel]
):
    """
    Базовый репозиторий SQLAlchemy.
    """

    _model_class: type[TModel]

    def __init__(self, uow: SQLAlchemyUnitOfWork):
        if not uow.session:
            raise SessionNotProvidedException("Сессия не инициализирована")
        self._session: AsyncSession = uow.session

    @abstractmethod
    def _model_to_entity(self, model: TModel) -> TEntity:
        """
        Преобразует ORM-модель в сущность предметной области.
        """
        raise NotImplementedError

    @abstractmethod
    def _entity_to_model(self, entity: TEntity) -> TModel:
        """
        Преобразует сущность в ORM-модель.
        """
        raise NotImplementedError

    async def add(self, entity: TEntity) -> TEntity | None:
        """
        Добавляет сущность в базу данных и возвращает её.
        """
        model = self._entity_to_model(entity)
        self._session.add(model)
        await self._session.flush()
        return self._model_to_entity(model)

    async def get_by_id(self, id: int) -> TEntity | None:
        """
        Получает сущность по id или возвращает None.
        """
        result: ScalarResult[TModel] = await self._session.scalars(
            select(self._model_class).filter_by(id=id))
        model = result.one_or_none()
        return self._model_to_entity(model) if model else None

    async def find_all(
        self,
        **filter_by: Any,
    ) -> list[TEntity]:
        """
        Находит все сущности, соответствующие фильтру.
        """
        result: ScalarResult[TModel] = await self._session.scalars(
            select(self._model_class).filter_by(**filter_by))
        return [self._model_to_entity(model) for model in result.all()]
