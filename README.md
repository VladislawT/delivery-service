### Микросервис для службы международной доставки


[![Python](https://img.shields.io/badge/python-3.12%2B-blue)](#installation-guide)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![MySQL](https://img.shields.io/badge/MySQL-database-4479A1?logo=mysql&logoColor=white)](https://www.mysql.com)
[![Redis](https://img.shields.io/badge/Redis-cache-DC382D?logo=redis&logoColor=white)](https://redis.io)
[![RabbitMQ](https://img.shields.io/badge/RabbitMQ-broker-FF6600?logo=rabbitmq&logoColor=white)](https://www.rabbitmq.com)
[![Tests](https://img.shields.io/badge/tests-pytest-blue)](#testing)
[![Architecture](https://img.shields.io/badge/architecture-DDD%20&%20Clean%20architecture-green)](#architecture)

### Описание

Микросервис для регистрации и расчёта стоимости доставки международных посылок. Построен по принципам Domain-Driven Design (DDD) и чистой архитектуры. Использует технологии:

* FastAPI и Pydantic - REST API и валидация данных
* RabbitMQ - асинхронная регистрация посылок с расчётом стоимости
* Redis - кэширование курса USD к RUB
* MySQL - основная база данных
* Swagger (OpenAPI) - автоматическая документация API
* Docker and docker-compose - развёртывание и управление зависимостями

##### REST API:

* `POST /parcels`
  Зарегистрировать новую посылку.
  Вход: JSON с названием, весом, типом и ценностью содержимого в USD.
  Посылка отправляется в очередь RabbitMQ, где воркер рассчитывает стоимость доставки и сохраняет данные в базу.

* `GET /parcels/types`
  Получить список доступных типов посылок: одежда, электроника, прочее.
  Данные берутся из отдельной таблицы базы данных.

* `GET /parcels`
  Получить список всех посылок текущего пользователя (отслеживается через cookie).
  Поддерживает:

  * Пагинацию: `limit`, `offset`
  * Фильтр по типу: `parcel_type_id`
  * Фильтр по статусу стоимости доставки: `has_delivery_price=true|false`

* `GET /parcels/{id}`
  Получить информацию о конкретной посылке.
  Включает название, вес, тип, ценность содержимого и рассчитанную стоимость доставки.

---

### Руководство по установке

Клонируйте репозиторий:

```bash
git clone https://github.com/VladislawT/delivery-service.git
cd delivery-service
```

Создайте файл окружения на основе примера:

```bash
cp .env.example .env
```

#### 1. Запуск через `docker-compose`

```bash
docker-compose up --build
```

После сборки и запуска приложение FastAPI будет доступно по адресу:

```
http://localhost:8000
```

Swagger documentation:

```
http://localhost:8000/docs
```

Миграции применяются автоматически при запуске, необходимые данные инициализируются.

Остановить и очистить контейнеры:

```bash
docker-compose down -v
```

#### 2. Запуск через `make`

Доступные команды `make`:

```bash
make up         # Запустить проект со сборкой (docker-compose up --build)
make down       # Остановить все сервисы (docker-compose down)
make run        # Запустить в фоне (docker-compose up -d)
make rebuild    # Пересобрать и перезапустить проект
make migrate    # Применить миграции вручную через Alembic
make nuke       # Полная очистка контейнеров

make install    # Установить зависимости через Poetry
make mypy       # Запустить проверку типов mypy
make ruff       # Запустить линтера ruff
```

#### 3. Запуск локально без Docker

Системные зависимости:

* Python 3.12+
* MySQL
* Redis
* RabbitMQ

#### Установка зависимостей

```bash
poetry install
```

Создайте файл .env и настройте переменные окружения для вашей системы (хосты и порты MySQL, Redis, RabbitMQ).

---

#### Применение миграций

Перед запуском проекта создайте таблицы в базе данных:

```bash
alembic upgrade head
```

Или через Makefile:

```bash
make migrate
```

---

#### Запуск приложения

Для локального запуска задайте переменную окружения PYTHONPATH=src.

---

#### Запуск приложения FastAPI

```bash
PYTHONPATH=src python3 src/main.py
```

Приложение будет доступно по адресу:
`http://localhost:8000`
Документация Swagger:
`http://localhost:8000/docs`

#### Запуск воркера RabbitMQ

```bash
PYTHONPATH=src python3 src/worker.py
```

---

### Тестирование

Проект содержит модульные тесты на `pytest`.

#### Запуск тестов

```bash
pytest
```
Можно также через `make`:

```bash
make test
```

---

### Архитектура

Проект построен по принципам Domain-Driven Design (DDD) и чистой архитектуры.
Все зависимости направлены внутрь - от внешних слоёв к бизнес-логике.

#### Структура проекта

```
src/
├── delivery_service/
│   ├── application/     
│   ├── domain/    
│   ├── infrastructure/  
│   ├── main/   
│   └── presentation/     
│── main.py           
└── worker.py         
```

#### Описание слоёв

* **application**
  Сценарии использования, реализующие бизнес-логику; работают с абстрактными репозиториями и внешними сервисами.

* **domain**
  Ядро предметной области: сущности (Parcel, ParcelType), объекты-значения и интерфейсы.
  Также содержит базовую логика расчёта стоимости доставки.

* **infrastructure**
  Конкретные реализации внешних интерфейсов: брокеры сообщений, доступ к базе данных через SQLAlchemy, API курсов валют, логгеры, кэширование в Redis.

* **main**
  Точки входа приложения: FastAPI, RabbitMQ, CLI.

* **presentation**
  Интерфейс приложения: маршруты FastAPI, схемы проверки, преобразователи DTO в сущности, обработка ошибок.
---

#### Правило зависимостей

* `domain` не импортирует `application`, `infrastructure`, `presentation`, а также `fastapi`, `sqlalchemy`, `pydantic`.
* `application` не импортирует `infrastructure` и `presentation`.
* Pydantic-схемы живут только в `presentation`, ORM-модели только в `infrastructure/db`.
  Преобразование в сущности делают репозитории и мапперы.

#### Поток регистрации посылки

1. `POST /parcels` роут валидирует схему и вызывает `RegisterParcelUseCase`.
2. Посылка публикуется в очередь RabbitMQ через порт.
3. Воркер (`consumer`) принимает сообщение, считает стоимость по курсу USD/RUB (Redis) и сохраняет посылку в MySQL.

#### Возможности архитектуры

* Заменить FastAPI другим фреймворком без изменения бизнес-логики.
* Заменить брокер, базу данных или источник курса валют, реализовав соответствующий порт.
* Тестировать сценарии использования без БД и брокера: в модульных тестах подставляются фейковые порты.
