import pytest
import requests

from data import Urls, generate_random_string
from user_create import register_new_courier_and_return_login_password


@pytest.fixture
def generate_courier_data():
    payload = {
        "login": generate_random_string(10),
        "password": generate_random_string(10),
        "firstName": generate_random_string(10)
    }
    yield payload

    login_response = requests.post(Urls.COURIER_LOGIN, data={
        "login": payload["login"],
        "password": payload["password"]
    })
    if login_response.status_code == 200:
        courier_id = login_response.json().get("id")
        requests.delete(f"{Urls.COURIER_DELETE}{courier_id}")


@pytest.fixture
def created_courier():
    courier_data = register_new_courier_and_return_login_password()
    yield courier_data

    login_response = requests.post(Urls.COURIER_LOGIN, data={
        "login": courier_data[0],
        "password": courier_data[1]
    })
    if login_response.status_code == 200:
        courier_id = login_response.json().get("id")
        requests.delete(f"{Urls.COURIER_DELETE}{courier_id}")
