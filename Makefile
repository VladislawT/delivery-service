.PHONY: up down run rebuild migrate nuke install mypy ruff test

up:
	docker-compose up --build

down:
	docker-compose down

run:
	docker-compose up -d

rebuild:
	docker-compose down
	docker-compose up --build

migrate:
	docker-compose run --rm alembic

nuke:
	docker-compose down -v --remove-orphans

install:
	poetry install

mypy:
	mypy . --explicit-package-bases

ruff:
	ruff check .

test:
	pytest .