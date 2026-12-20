


class Urls:
    BASE_URL = "https://qa-scooter.education-services.ru"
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

class ResponseMessages:
    COURIER_LOGIN_ALREADY_EXISTS = "Этот логин уже используется. Попробуйте другой."
    COURIER_NOT_ENOUGH_DATA_CREATE = "Недостаточно данных для создания учетной записи"
    COURIER_NOT_ENOUGH_DATA_LOGIN = "Недостаточно данных для входа"
    COURIER_ACCOUNT_NOT_FOUND = "Учетная запись не найдена"
