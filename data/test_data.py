import random
import string

class CourierData:
    # Статические данные (константы)
    VALID_LOGIN = "test_courier"
    VALID_PASSWORD = "123456"
    VALID_FIRST_NAME = "Иван"
    
    INVALID_LOGIN = "не_существующий"
    INVALID_PASSWORD = "wrong_pass"
    
    # Методы-генераторы случайных данных
    @staticmethod
    def generate_random_login():
        """Генерирует случайный логин для курьера"""
        letters = string.ascii_lowercase
        return ''.join(random.choice(letters) for i in range(10))
    
    @staticmethod
    def generate_random_password():
        """Генерирует случайный пароль для курьера"""
        letters = string.ascii_lowercase + string.digits
        return ''.join(random.choice(letters) for i in range(10))
    
    @staticmethod
    def generate_random_first_name():
        """Генерирует случайное имя для курьера"""
        letters = string.ascii_lowercase
        return ''.join(random.choice(letters) for i in range(10))
    
    # Данные для параметризации тестов (обновлённый формат)
    MISSING_FIELDS = [
        ("login", {"password": "pass123", "firstName": "Иван"}),      # нет login
        ("password", {"login": "test_user", "firstName": "Иван"}),    # нет password
        ("firstName", {"login": "test_user", "password": "pass123"})  # нет firstName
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