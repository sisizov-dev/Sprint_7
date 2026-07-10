import pytest
import allure
from helpers.courier_helpers import register_new_courier_and_return_login_password
from helpers.api_helpers import login_courier, delete_courier


@pytest.fixture
@allure.step("Создаём курьера и возвращаем его данные")
def create_and_get_courier_data():
    # Создаём курьера
    login, password, first_name = register_new_courier_and_return_login_password()
    
    # Получаем ID курьера через логин
    login_response = login_courier({"login": login, "password": password})
    courier_id = login_response.json()["id"]
    
    yield login, password, first_name
    
    # Удаляем курьера
    delete_courier(courier_id)
    
    # Проверяем, что курьер действительно удалён
    login_after = login_courier({"login": login, "password": password})
    assert login_after.status_code == 404, "Курьер не был удалён"
    assert login_after.json()["message"] == "Учетная запись не найдена", \
        "Сообщение об ошибке не соответствует ожидаемому"