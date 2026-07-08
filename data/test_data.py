class CourierData:
    VALID_LOGIN = "test_courier"
    VALID_PASSWORD = "123456"
    VALID_FIRST_NAME = "Иван"
    
    INVALID_LOGIN = "не_существующий"
    INVALID_PASSWORD = "wrong_pass"
    
    MISSING_FIELDS = [
        {"login": "test", "password": "123"},  # нет firstName
        {"login": "test", "firstName": "Иван"},  # нет password
        {"password": "123", "firstName": "Иван"},  # нет login
    ]

class OrderData:
    COLORS = [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []  # без цвета
    ]
    # Базовые данные для заказа
    BASE_ORDER = {
        "firstName": "Алексей",
        "lastName": "Смирнов",
        "address": "ул. Пушкина, 10",
        "metroStation": 1,
        "phone": "+79001234567",
        "rentTime": 5,
        "deliveryDate": "2026-07-10",
        "comment": "Тестовый заказ"
    }
    