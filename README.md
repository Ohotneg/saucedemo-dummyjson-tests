# Автоматизация тестирования SauceDemo и DummyJSON

## Описание проекта

Проект посвящён автоматизации тестирования веб-приложения [SauceDemo](https://www.saucedemo.com/) и REST API-сервиса [DummyJSON](https://dummyjson.com/).

В проекте реализованы UI- и API-автотесты на Python с использованием Pytest, Selenium и Requests. Для организации UI-тестов применяется паттерн Page Object Model.

## Используемые технологии

- **Python 3.12** — язык программирования.
- **Pytest** — организация и запуск тестов.
- **Selenium WebDriver** — UI-тестирование.
- **Requests** — API-тестирование.
- **Page Object Model** — организация UI-тестов.
- **Allure** — формирование тестовых отчётов.
- **pytest-xdist** — параллельный запуск тестов.
- **Flake8** — проверка стиля кода.
- **Docker и Docker Compose** — контейнеризация и запуск тестов.
- **Jenkins** — автоматизация CI.

## Структура проекта

```text
saucedemo-dummyjson-tests/
├── api/
│   └── client.py              # API-клиент
├── config/
│   ├── settings.py            # Настройки API
│   └── ui_settings.py         # Настройки UI
├── pages/                     # Page Objects
│   ├── cart_page.py
│   ├── checkout_page.py
│   ├── inventory_page.py
│   ├── login_page.py
│   └── product_page.py
├── tests/
│   ├── api/                   # API-тесты
│   │   ├── test_auth.py
│   │   ├── test_products.py
│   │   └── test_users.py
│   └── ui/                    # UI-тесты
│       ├── test_checkout.py
│       ├── test_inventory.py
│       └── test_login.py
├── conftest.py                # Общие фикстуры Pytest
├── pytest.ini                 # Конфигурация Pytest
├── requirements.txt           # Зависимости проекта
├── .flake8                    # Настройки Flake8
├── Dockerfile                 # Сборка Docker-образа
├── docker-compose.yml         # Конфигурация Docker Compose
└── Jenkinsfile                # Jenkins Pipeline
```

## Состав тестов

В проекте реализовано 43 тестовых сценария:

**API-тестирование DummyJSON (29 тестов):**
- Авторизация: успешная, с неверными данными, обновление токена.
- Пользователи: получение списка, получение по ID, проверка несуществующего пользователя.
- Товары: получение списка и отдельных товаров, поиск, фильтрация по категориям, сортировка и пагинация.

**UI-тестирование SauceDemo (14 тестов):**
- Авторизация: успешная и с некорректными данными.
- Каталог товаров: отображение, сортировка, открытие карточки товара.
- Корзина: добавление, отображение и удаление товаров.
- Оформление заказа: проверка обязательных полей и успешное оформление.

## Локальный запуск

### 1. Клонирование репозитория

```bash
git clone https://github.com/Ohotneg/saucedemo-dummyjson-tests.git
cd saucedemo-dummyjson-tests
```

### 2. Создание виртуального окружения

```bash
python -m venv .venv
```

Активация окружения:

Windows:
```powershell
.venv\Scripts\activate
```

Linux / macOS:
```bash
source .venv/bin/activate
```

### 3. Установка зависимостей

```bash
pip install -r requirements.txt
```

Для локального запуска UI-тестов необходим установленный Google Chrome.

### 4. Запуск тестов

Запуск всех тестов:

```bash
pytest -v
```

Параллельный запуск в двух процессах:

```bash
pytest -n 2 -v
```

### 5. Формирование Allure-отчёта

Запуск тестов с сохранением результатов:

```bash
pytest --clean-alluredir --alluredir=allure-results -v
```

Просмотр отчёта:

```bash
allure serve allure-results
```

Для просмотра отчёта необходим установленный Allure Commandline.

### 6. Проверка стиля кода

```bash
flake8 .
```

## Запуск через Docker Compose

Для запуска необходимы установленные Docker и Docker Compose.

Выполнить команду из корневой директории проекта:

```bash
docker compose up --build --exit-code-from tests
```

В процессе запуска:
- Собирается Docker-образ с необходимыми зависимостями и Google Chrome.
- Запускается Selenium Standalone Chrome.
- Тесты выполняются в headless-режиме с использованием двух workers.
- Результаты Allure сохраняются в локальную директорию `allure-results`.

Остановка и удаление контейнеров:

```bash
docker compose down
```

## Jenkins Pipeline

Для проекта настроен Jenkins Pipeline, выполняющий следующие этапы:

1. **Checkout** — получение исходного кода из GitHub.
2. **Code Style** — проверка стиля кода с помощью Flake8.
3. **Run tests** — запуск UI- и API-тестов через Docker Compose.
4. **Allure Report** — формирование и сохранение отчёта по результатам тестирования.
5. **Cleanup** — остановка и удаление контейнеров после завершения Pipeline.

При обнаружении ошибок Flake8 выполнение Pipeline останавливается до запуска тестов.

Результаты тестирования и Allure-отчёт доступны в Jenkins после выполнения сборки.

## Репозиторий

[GitHub — saucedemo-dummyjson-tests](https://github.com/Ohotneg/saucedemo-dummyjson-tests)