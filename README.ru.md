# Проверка бронирования

[English](README.md) · [Русский](README.ru.md) · [Открыть демо](https://den8er.github.io/booking-api-tests/?lang=ru)

Два клиента претендуют на одно время. Изучите тесты API, защищающие последний свободный слот.

[![Проверка бронирования](docs/preview-ru.png)](https://den8er.github.io/booking-api-tests/?lang=ru)

## Проверить контракт

Из корня репозитория, Python 3.11. Создайте окружение командой `python -m venv .venv`. Активация в PowerShell — `.\.venv\Scripts\Activate.ps1`, в macOS/Linux — `source .venv/bin/activate`.

```sh
python -m pip install -r requirements.txt
python -m pytest -v

```

[Разбор регрессии](CASE.md). Запуск API — `python -m uvicorn app:app`, интерфейс запросов — `http://127.0.0.1:8000/docs`. В демо один календарь без учётных записей.

## Как устроен проект

Начните с `test_bookings.py`. Фиксированные часы и отдельная БД для каждого теста делают результаты воспроизводимыми. Два клиента синхронизируются перед отправкой запросов. Уникальность слота проверяет SQLite после приведения времени к UTC.

В папке `docs/` находится статическая демонстрация на примерах. Для обработки собственных данных используйте Python-команду выше.

Denis Matskov · Специалист по Data Science и AI-тренер · [Портфолио](https://den8er.github.io/Den8er/?lang=ru)
