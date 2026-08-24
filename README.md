# Тестовое задание: Автоматизация тестов для проверки базовых операций REST API

## Описание проекта

Набор автоматизированных тестов на Python с использованием библиотеки **pytest** для проверки базовых операций REST API (GET, POST, PUT, DELETE) эндпоинта /posts публичного API JSONPlaceholder:

- **Методы:** `Get`, `POST`, `PUT`, `DELETE`
- **Эндпоинт:** `/posts`
- **Базовый URL:** `https://jsonplaceholder.typicode.com`

## Установка зависимостей

### Создание виртуального окружения

```bash
python -m venv .venv
source .venv/bin/activate        # Linux/macOS
.venv\Scripts\activate           # Windows
```

### Установка зависимостей

```bash
pip install -r requirements.txt
```

### Запуск тестов

```bash
# Запуск всех тестов с подробным выводом
pytest tests/ -v

# Запуск с выводом print-сообщений
pytest tests/ -v -s

# Запуск класса
pytest tests/test_posts.py::TestPosts -v

# Запуск с отдельного метода в классе(на примере первого)
pytest tests/test_posts.py::Testposts::test_get_all_posts -v

```

## Структура проекта

``````text
pytest2-tivali/
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   └── test_posts.py
├── .gitignore
├── README.md
└── requirements.txt
``````

## Назначение файлов

| Файл | Назначение                                                                        |
|---|--------------------------------------------------------------------------------------|
| `tests/test_signup.py` | Тесты для эндпоинта /posts                                      |
| `tests/conftest.py`    |Фикстуры pytest                                                  |
| `tests/__init__.py`    | Инициализация пакета тестов                                     |
| `requirements.txt`     | Зависимости проекта                                             |
| `README.md`            | Описание проекта, инструкции по запуску, структура, назначение файлов |
| `.gitignore`           | Исключения для Git                   |
