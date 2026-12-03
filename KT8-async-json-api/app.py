"""Асинхронный клиент для получения JSON по HTTP."""

import asyncio
from typing import Any

import aiohttp


async def get_json(url: str) -> Any | None:
    """Выполняет GET-запрос и возвращает JSON при HTTP 200.

    Для неуспешного HTTP-статуса, некорректного JSON или сетевой ошибки
    возвращает None.
    """
    timeout = aiohttp.ClientTimeout(total=10)
    try:
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.get(url) as response:
                if response.status != 200:
                    return None
                return await response.json()
    except (aiohttp.ClientError, asyncio.TimeoutError, ValueError):
        return None
