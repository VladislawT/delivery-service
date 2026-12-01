import json
from dataclasses import asdict

import aio_pika

from delivery_service.application.dto.parcel import ParcelDTO
from delivery_service.application.exceptions import ApplicationError
from delivery_service.application.ports.logger import ILogger
from delivery_service.infrastructure.config import settings


class ParcelProducer:
    """
    Producer для регистрации посылок.
    """

    def __init__(
        self,
        logger: ILogger,
        rabbitmq_url: str = settings.RABBITMQ_URL,
        queue_name: str = "register_parcel",
    ):
        self._rabbitmq_url = rabbitmq_url
        self._queue_name = queue_name
        self._logger = logger

    async def publish(self, parcel: ParcelDTO) -> None:
        """
        Отправляет DTO посылки в очередь RabbitMQ.
        """
        try:
            self._logger.info(
                f"Подключение к RabbitMQ по адресу {self._rabbitmq_url}"
            )
            connection = await aio_pika.connect_robust(self._rabbitmq_url)
            async with connection:
                channel = await connection.channel()
                await channel.declare_queue(self._queue_name, durable=True)
                await channel.default_exchange.publish(
                    aio_pika.Message(body=json.dumps(asdict(parcel)).encode()),
                    routing_key=self._queue_name,
                )
                self._logger.info(
                    f"Сообщение опубликовано в очередь '{self._queue_name}'"
                )
        except Exception as e:
            self._logger.error(
                f"Не удалось опубликовать сообщение в очередь RabbitMQ '{self._queue_name}': {e}"
            )
            raise ApplicationError("Не удалось зарегистрировать посылку")
