import pytest
import allure
from helpers.courier_helpers import register_new_courier_and_return_login_password

@pytest.fixture
@allure.step("Создаём курьера и возвращаем его данные")
def create_and_get_courier_data():
    """Фикстура создаёт курьера и возвращает его логин, пароль и имя"""
    login, password, first_name = register_new_courier_and_return_login_password()
    
    # Если регистрация не удалась, логин будет пустым
    if not login:
        pytest.fail("Не удалось создать курьера для теста")
    
    return login, password, first_name