import allure
import pytest

from api_clients.courier_api import CourierApi
from data import ResponseMessages
from user_create import generate_random_string


@allure.feature("Создание курьера")
class TestCourierCreate:

    @allure.title("Успешное создание курьера")
    def test_create_courier_success(self, generate_courier_data):
        response = CourierApi.create_courier(generate_courier_data)

        assert response.status_code == 201
        assert response.json() == {"ok": True}

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_create_duplicate_courier_error(self, generate_courier_data):
        CourierApi.create_courier(generate_courier_data)
        second_response = CourierApi.create_courier(generate_courier_data)

        assert second_response.status_code == 409
        assert second_response.json()["message"] == ResponseMessages.COURIER_LOGIN_ALREADY_EXISTS

    @allure.title("Нельзя создать курьера с уже существующим логином")
    def test_create_courier_existing_login_error(self, generate_courier_data):
        CourierApi.create_courier(generate_courier_data)

        duplicate_login_payload = {
            "login": generate_courier_data["login"],
            "password": generate_random_string(10),
            "firstName": generate_random_string(10)
        }
        response = CourierApi.create_courier(duplicate_login_payload)

        assert response.status_code == 409
        assert ResponseMessages.COURIER_LOGIN_ALREADY_EXISTS in response.json()["message"]

    @allure.title("Ошибка при создании курьера без обязательного поля: {missing_field}")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_create_courier_missing_required_field_error(self, missing_field):
        payload = {
            "login": generate_random_string(10),
            "password": generate_random_string(10),
            "firstName": generate_random_string(10)
        }
        del payload[missing_field]

        response = CourierApi.create_courier(payload)

        assert response.status_code == 400
        assert response.json()["message"] == ResponseMessages.COURIER_NOT_ENOUGH_DATA_CREATE
