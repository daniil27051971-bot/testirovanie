# Petstore API Testing — КТ5

## Описание проекта

Проект содержит автоматизированные API-тесты для Swagger Petstore API с использованием Pytest, Allure, Pydantic и HTTPX.

## Технологии

- Python 3.13
- Pytest
- Allure Report
- Pydantic v2
- HTTPX
- JSON Schema
- Faker

## Установка

Создать виртуальное окружение:

    python -m venv .venv

Установить зависимости:

    python -m pip install -r requirements.txt

## Запуск тестов

    python -m pytest

## Формирование Allure-отчёта

Для работы необходимы Java и Allure Commandline.

    allure serve allure-results

## Реализованные сценарии

1. Создание питомца.
2. Получение питомца по ID.
3. Обновление имени и статуса питомца.
4. Удаление питомца и проверка его отсутствия.
5. Поиск питомцев по статусам available, pending и sold.
6. Получение несуществующего питомца с проверкой ответа API через Pydantic.

## Результаты

Последний успешный запуск: 16 passed.

В Allure реализовано прикрепление HTTP Request и Response с информацией о запросах и ответах API.
