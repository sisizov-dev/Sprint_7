import random
import string

class CourierData:
    # Невалидные данные (для тестов ошибок)
    INVALID_LOGIN = "не_существующий"
    INVALID_PASSWORD = "wrong_pass"
    
    # Данные для параметризации тестов логина
    LOGIN_PAYLOADS = {
        "invalid_login": {"login": INVALID_LOGIN, "password": "123456"},
        "invalid_password": {"login": "test_courier", "password": INVALID_PASSWORD},
        "nonexistent": {"login": "user_not_exist", "password": "pass_not_exist"}
    }
    
    MISSING_LOGIN_FIELDS = [
        ("login", {"password": "123456"}),       # нет логина
        ("password", {"login": "test_courier", "password": ""})  # нет пароля
    ]

    # Генераторы случайных данных
    @staticmethod
    def generate_random_login():
        letters = string.ascii_lowercase
        return ''.join(random.choice(letters) for i in range(10))
    
    @staticmethod
    def generate_random_password():
        letters = string.ascii_lowercase + string.digits
        return ''.join(random.choice(letters) for i in range(10))
    
    @staticmethod
    def generate_random_first_name():
        letters = string.ascii_lowercase
        return ''.join(random.choice(letters) for i in range(10))
    
    # Данные для параметризации тестов создания курьера
    MISSING_FIELDS = [
        ("login", {"password": "pass123", "firstName": "Иван"}),      # нет login
        ("password", {"login": "test_user", "firstName": "Иван"})     # нет password
    ]

class OrderData:
    COLORS = [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []  
    ]
    
    BASE_ORDER = {
        "firstName": "Алексей",
        "lastName": "Смирнов",
        "address": "ул. Пушкина, 10",
        "metroStation": 1,
        "phone": "+79001234567",
        "rentTime": 5,
        "deliveryDate": "2026-07-10",
        "comment": "Тестовый заказ",
        "color": [] 
    }