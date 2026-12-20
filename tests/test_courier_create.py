import allure
import pytest
import requests

from data import Urls, generate_random_string


@allure.feature("Создание курьера")
class TestCourierCreate:

    @allure.title("Успешное создание курьера")
    def test_create_courier_success(self, generate_courier_data):
        response = requests.post(Urls.COURIER_CREATE, data=generate_courier_data)

        assert response.status_code == 201
        assert response.json() == {"ok": True}

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_create_duplicate_courier_error(self, generate_courier_data):
        requests.post(Urls.COURIER_CREATE, data=generate_courier_data)
        second_response = requests.post(Urls.COURIER_CREATE, data=generate_courier_data)

        assert second_response.status_code == 409
        assert second_response.json()["message"] == "Этот логин уже используется. Попробуйте другой."

    @allure.title("Нельзя создать курьера с уже существующим логином")
    def test_create_courier_existing_login_error(self, generate_courier_data):
        requests.post(Urls.COURIER_CREATE, data=generate_courier_data)

        duplicate_login_payload = {
            "login": generate_courier_data["login"],
            "password": generate_random_string(10),
            "firstName": generate_random_string(10)
        }
        response = requests.post(Urls.COURIER_CREATE, data=duplicate_login_payload)

        assert response.status_code == 409
        assert "Этот логин уже используется" in response.json()["message"]

    @allure.title("Ошибка при создании курьера без обязательного поля: {missing_field}")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_create_courier_missing_required_field_error(self, missing_field):
        payload = {
            "login": generate_random_string(10),
            "password": generate_random_string(10),
            "firstName": generate_random_string(10)
        }
        del payload[missing_field]

        response = requests.post(Urls.COURIER_CREATE, data=payload)

        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для создания учетной записи"
