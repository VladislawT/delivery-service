import asyncio

from delivery_service.main.rabbitmq import start_consumer


def run_worker() -> None:
    """
    Запускает процесс RabbitMQ.
    """
    asyncio.run(start_consumer())


if __name__ == "__main__":
    run_worker()
