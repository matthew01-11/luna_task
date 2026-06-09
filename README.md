# Тестовое задание для МКК «Луна» (бренд Небус)

Автотесты API QIWI Wallet с использованием Playwright (Python) + Pytest и коллекция Postman.

## Что проверяется
1. Доступность сервиса — проверка, что API отвечает корректной структурой.
2. Баланс кошелька — баланс каждого счёта с признаком hasBalance=True должен быть положительным (>0).
3. Создание платежа — создание платежа на 1 рубль. Исполнение платежа — ожидание (polling) перехода транзакции в статус SUCCESS.

## Технологии
Python 3.10+, Playwright (APIRequestContext), Pytest, Pydantic, python-dotenv.

## Структура проекта

api/ # Клиенты для работы с API  
    --client.py # Базовый HTTP-клиент (Playwright)  
    --balance_api.py # Запросы баланса  
    --payment_api.py # Создание платежа  
    --transaction_api.py # Получение информации о транзакции  
models/ # Pydantic-модели для валидации ответов  
    --balance_response_model.py  
    --payment_response_model.py  
    --transaction_history_response_model.py  
tests/ # Автотесты  
    --conftest.py # Фикстуры (api_context, payment_api, person_id и др.)  
    --test_healthcheck.py # Проверка доступности сервиса  
    --test_balance.py # Проверка положительного баланса  
    --test_payments.py # Создание + исполнение платежа  
utils/ # Утилиты  
    --data_generator.py # Генерация тестовых данных (payload)  
    --postman/ # Коллекция Postman (экспорт)  
    --Luna_task.postman_collection.json  
.env # Файл с переменными окружения  
.env-example # Пример переменных окружения  
config.py # Загрузка конфигурации из .env  
.gitignore  
README.md 

## Установка и запуск
1. Клонировать репозиторий
2. Создать виртуальное окружение: python -m venv .venv, активировать: source .venv/bin/activate (или .venv\Scripts\activate на Windows)
3. Установить зависимости: pip install requirements.txt, также выполнить команду playwright install для установки браузеров
4. Настроить переменные окружения: скопировать .env-example в .env и подставить необходимые данные
5. Запустить тесты: pytest tests/ -s -v

## Postman-коллекция
Файл postman/Luna_task.postman_collection.json содержит те же запросы. Импортировать в Postman, добавить необходимые переменные.
