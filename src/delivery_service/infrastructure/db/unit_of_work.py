from types import TracebackType

from sqlalchemy.ext.asyncio import AsyncSession

from delivery_service.application.exceptions import (
    DatabaseOperationException,
    SessionNotProvidedException,
)
from delivery_service.application.ports.unit_of_work import IUnitOfWork

from .database import async_session_maker


class SQLAlchemyUnitOfWork(IUnitOfWork):
    """
    Реализация шаблона unit of work в SQLAlchemy.
    """

    def __init__(self) -> None:
        if not async_session_maker:
            raise SessionNotProvidedException("Сессия не инициализирована")
        self._sessionmaker = async_session_maker
        self._session: AsyncSession | None = None

    @property
    def session(self) -> AsyncSession | None:
        """
        Возвращает текущую сессию базы данных.
        """
        return self._session

    async def __aenter__(self) -> "SQLAlchemyUnitOfWork":
        """
        Открывает новый контекст сессии.
        """
        self._session = self._sessionmaker()
        return self

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> None:
        """
        Фиксирует или откатывает сессию при выходе.
        """
        try:
            if exc_type is None:
                await self.commit()
            else:
                raise Exception
        except Exception:
            await self.rollback()
            raise DatabaseOperationException(
                f"Ошибка операции с базой данных: {exc_val}"
            )
        finally:
            if self._session:
                await self._session.close()
            else:
                raise SessionNotProvidedException("Сессия не инициализирована")

    async def commit(self) -> None:
        """
        Фиксирует изменения сессии.
        """
        if self._session:
            await self._session.commit()
        else:
            raise SessionNotProvidedException("Сессия не инициализирована")

    async def rollback(self) -> None:
        """
        Откатывает изменения сессии.
        """
        if self._session:
            await self._session.rollback()
        else:
            raise SessionNotProvidedException("Сессия не инициализирована")
