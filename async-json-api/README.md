# Асинхронный JSON API — практическое задание

## 1. Создание и активация виртуального окружения

Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Windows CMD:

```cmd
py -m venv .venv
.venv\Scripts\activate.bat
```

Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## 2. Установка библиотек

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

В проекте используются все библиотеки из задания: `aiohttp`, `pytest`,
`pytest-aiohttp`, `pytest-cov`, `allure-pytest`, а также `pytest-asyncio`
для поддержки `pytest.mark.asyncio`.

## 3. Реализация

Файл `app.py` содержит асинхронную функцию `get_json(url)`. Она выполняет
GET-запрос через `aiohttp`, возвращает JSON при HTTP 200 и `None` при
HTTP-ошибке, некорректном JSON или сетевой ошибке.

## 4. Тестирование

Файл `tests/test_app.py` содержит четыре асинхронных теста. Для изоляции
используется локальный сервер `pytest-aiohttp`: внешний API и ключи не нужны.
Проверяются успешный JSON, HTTP 404, некорректный JSON и некорректный URL.
В тестах используется стандартная фикстура `event_loop` из `pytest-asyncio`, маркер `pytest.mark.asyncio` и метаданные
Allure (feature, story, title, description, severity, tags).

Запуск тестов, покрытия и создание результатов Allure:

```bash
python -m pytest --cov=app --cov-report=term --alluredir=allure-results
```

Отдельный текстовый отчёт Coverage:

```bash
python -m coverage report
```

HTML-отчёт Coverage (дополнительно):

```bash
python -m pytest --cov=app --cov-report=html --alluredir=allure-results
```

Просмотр отчёта Allure (нужен установленный Allure Commandline и Java):

```bash
allure serve allure-results
```

## 5. Критерии проверки

- Все тесты должны завершиться успешно (`4 passed`).
- Покрытие `app.py` должно быть высоким; конфигурация требует не менее 90%.
- В Allure должны отображаться названия, описания, приоритеты, feature/story и теги тестов.

Если команда `allure` не найдена, установите Allure Commandline отдельно:
https://allurereport.org/docs/install/
