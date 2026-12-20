import random
import string


class Urls:
    BASE_URL = "https://qa-scooter.praktikum-services.ru"
    COURIER_CREATE = f"{BASE_URL}/api/v1/courier"
    COURIER_LOGIN = f"{BASE_URL}/api/v1/courier/login"
    COURIER_DELETE = f"{BASE_URL}/api/v1/courier/"
    ORDERS = f"{BASE_URL}/api/v1/orders"


class OrderData:
    @staticmethod
    def get_base_order():
        return {
            "firstName": "Сара",
            "lastName": "Коннор",
            "address": "Лос-Анджелес, Калифорния",
            "metroStation": 3,
            "phone": "+7 911 911 11 11",
            "rentTime": 5,
            "deliveryDate": "2026-12-25",
            "comment": "hasta la vista, baby"
        }


def generate_random_string(length=10):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))
