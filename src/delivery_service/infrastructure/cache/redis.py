import json
from typing import Any

import redis.asyncio as redis

from delivery_service.application.ports.cache import ICache
from delivery_service.application.ports.logger import ILogger
from delivery_service.infrastructure.config import settings


class RedisCache(ICache):
    """
    Реализация интерфейса ICache на основе Redis.
    """

    def __init__(
        self,
        logger: ILogger,
        host: str = settings.REDIS_HOST,
        port: int = settings.REDIS_PORT,
    ):
        self._redis = redis.Redis(host=host, port=port, decode_responses=True)
        self._logger = logger

    async def get(self, key: str) -> Any | None:
        """
        Получает закэшированное значение из Redis по ключу.
        """
        try:
            data = await self._redis.get(key)
            result = json.loads(data) if data else None
            if result:
                self._logger.info(
                    f"Получены закэшированные данные для ключа {key}:"
                    f"{result} из Redis"
                )
            return result
        except Exception as e:
            self._logger.error(f"Не удалось прочитать из Redis ключ {key}: {e}")
            return None

    async def set(
        self, key: str, value: Any, ttl: int = settings.REDIS_TTL
    ) -> None:
        """
        Сохраняет значение в Redis с TTL.
        """
        try:
            json_data = json.dumps(value)
            await self._redis.set(key, json_data, ex=ttl)
            self._logger.info(
                f"Установлены данные для ключа {key}:{json_data} в Redis с TTL {ttl}"
            )
        except Exception as e:
            self._logger.error(
                f"Не удалось записать в Redis ключ {key} со значением {value}: {e}"
            )
