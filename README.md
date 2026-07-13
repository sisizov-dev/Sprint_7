# Проект Sprint_7: Автотестирование API учебного сервиса «Яндекс Самокат»

## Описание проекта
Проект содержит набор автоматических тестов для проверки API учебного сервиса «Яндекс Самокат».  
Тесты покрывают основные сценарии работы с курьером, заказами и списком заказов.

**Документация API:** [qa-scooter.praktikum-services.ru/docs/](https://qa-scooter.praktikum-services.ru/docs/)

---

## Структура проекта
Sprint_7/
├── tests/
│ ├── test_create_courier.py # Тесты создания курьера
│ ├── test_login_courier.py # Тесты авторизации курьера
│ ├── test_create_order.py # Тесты создания заказа (параметризация по цветам)
│ └── test_orders_list.py # Тест получения списка заказов
├── helpers/
│ ├── api_helpers.py # Базовые функции для запросов к API
│ └── courier_helpers.py # Генератор уникальных данных для курьера
├── data/
│ └── test_data.py # Тестовые данные (константы, параметры, генераторы)
├── conftest.py # Фикстуры pytest
├── requirements.txt # Зависимости проекта
├── .gitignore
└── README.md
