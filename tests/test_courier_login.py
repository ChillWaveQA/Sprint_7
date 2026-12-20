import allure
import pytest

from api_clients.courier_api import CourierApi
from data import ResponseMessages
from user_create import generate_random_string


@allure.feature("Логин курьера")
class TestCourierLogin:

    @allure.title("Успешная авторизация курьера возвращает id")
    def test_courier_login_success(self, created_courier):
        login, password, _ = created_courier
        response = CourierApi.login_courier({
            "login": login,
            "password": password
        })

        assert response.status_code == 200
        assert "id" in response.json()
        assert isinstance(response.json()["id"], int)

    @allure.title("Ошибка авторизации при отсутствии обязательного поля: {missing_field}")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_courier_login_missing_field_error(self, created_courier, missing_field):
        login, password, _ = created_courier
        payload = {"login": login, "password": password}
        del payload[missing_field]

        response = CourierApi.login_courier(payload)

        assert response.status_code == 400
        assert response.json()["message"] == ResponseMessages.COURIER_NOT_ENOUGH_DATA_LOGIN

    @allure.title("Ошибка авторизации при неверном пароле")
    def test_courier_login_wrong_password_error(self, created_courier):
        login, _, _ = created_courier
        response = CourierApi.login_courier({
            "login": login,
            "password": generate_random_string(10)
        })

        assert response.status_code == 404
        assert response.json()["message"] == ResponseMessages.COURIER_ACCOUNT_NOT_FOUND

    @allure.title("Ошибка авторизации под несуществующим пользователем")
    def test_courier_login_nonexistent_user_error(self):
        response = CourierApi.login_courier({
            "login": generate_random_string(12),
            "password": generate_random_string(12)
        })

        assert response.status_code == 404
        assert response.json()["message"] == ResponseMessages.COURIER_ACCOUNT_NOT_FOUND
