import pytest
import allure
from helpers.courier_helpers import register_new_courier_and_return_login_password
from helpers.api_helpers import login_courier, delete_courier


@pytest.fixture
def create_and_get_courier_data(request):
    login, password, first_name = register_new_courier_and_return_login_password()
    
    # Получаем ID курьера для удаления
    login_response = login_courier({"login": login, "password": password})
    courier_id = login_response.json()["id"]
    
    # Определяем функцию очистки
    def fin():
        delete_courier(courier_id)
        # Проверка, что курьер удалён
        login_after = login_courier({"login": login, "password": password})
        assert login_after.status_code == 404, "Курьер не был удалён"
        assert login_after.json()["message"] == "Учетная запись не найдена"
    
    # Функция для очистки после теста
    request.addfinalizer(fin)
    
    # Возвращаем данные
    return login, password, first_name