"""Асинхронные тесты функции get_json."""

import asyncio

import allure
import pytest
from aiohttp import web

from app import get_json


@pytest.fixture
async def test_server(aiohttp_server):
    """Локальный HTTP-сервер с маршрутами для разных сценариев."""
    app = web.Application()

    async def success(_request):
        return web.json_response({"status": "ok", "value": 42})

    async def not_found(_request):
        return web.Response(status=404, text="Not found")

    async def invalid_json(_request):
        return web.Response(text="this is not json", content_type="application/json")

    app.router.add_get("/success", success)
    app.router.add_get("/not-found", not_found)
    app.router.add_get("/invalid-json", invalid_json)
    return await aiohttp_server(app)


@pytest.mark.asyncio
@allure.feature("Получение JSON")
@allure.story("Успешный HTTP-запрос")
@allure.title("get_json возвращает JSON при статусе 200")
@allure.description("Проверяет, что функция возвращает тело успешного JSON-ответа без изменений.")
@allure.severity(allure.severity_level.CRITICAL)
@allure.tag("json", "api", "success")
async def test_get_json_success(test_server, event_loop):
    result = await get_json(str(test_server.make_url("/success")))
    assert result == {"status": "ok", "value": 42}


@pytest.mark.asyncio
@allure.feature("Получение JSON")
@allure.story("HTTP-ошибка")
@allure.title("get_json возвращает None при статусе 404")
@allure.description("Проверяет обработку HTTP-ответа с кодом, отличным от 200.")
@allure.severity(allure.severity_level.NORMAL)
@allure.tag("json", "api", "http-error")
async def test_get_json_http_error(test_server, event_loop):
    result = await get_json(str(test_server.make_url("/not-found")))
    assert result is None


@pytest.mark.asyncio
@allure.feature("Получение JSON")
@allure.story("Некорректный ответ")
@allure.title("get_json возвращает None при некорректном JSON")
@allure.description("Проверяет, что ошибка декодирования JSON не приводит к падению тестируемой функции.")
@allure.severity(allure.severity_level.NORMAL)
@allure.tag("json", "api", "invalid-json")
async def test_get_json_invalid_json(test_server, event_loop):
    result = await get_json(str(test_server.make_url("/invalid-json")))
    assert result is None


@pytest.mark.asyncio
@allure.feature("Получение JSON")
@allure.story("Сетевая ошибка")
@allure.title("get_json возвращает None при некорректном URL")
@allure.description("Проверяет безопасную обработку некорректного URL.")
@allure.severity(allure.severity_level.NORMAL)
@allure.tag("json", "api", "network-error")
async def test_get_json_invalid_url(event_loop):
    result = await get_json("not-a-valid-url")
    assert result is None
