import pytest

from api_clients.courier_api import CourierApi
from user_create import (
    generate_random_string,
    register_new_courier_and_return_login_password,
)


@pytest.fixture
def generate_courier_data():
    payload = {
        "login": generate_random_string(10),
        "password": generate_random_string(10),
        "firstName": generate_random_string(10)
    }
    yield payload

    login_response = CourierApi.login_courier({
        "login": payload["login"],
        "password": payload["password"]
    })
    if login_response.status_code == 200:
        courier_id = login_response.json().get("id")
        CourierApi.delete_courier(courier_id)


@pytest.fixture
def created_courier():
    courier_data = register_new_courier_and_return_login_password()
    yield courier_data

    login_response = CourierApi.login_courier({
        "login": courier_data[0],
        "password": courier_data[1]
    })
    if login_response.status_code == 200:
        courier_id = login_response.json().get("id")
        CourierApi.delete_courier(courier_id)
