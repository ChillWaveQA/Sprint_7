import allure
import requests

from data import Urls


class CourierApi:
    @staticmethod
    @allure.step("Отправить запрос на создание курьера")
    def create_courier(payload):
        return requests.post(Urls.COURIER_CREATE, data=payload)

    @staticmethod
    @allure.step("Отправить запрос на авторизацию курьера")
    def login_courier(payload):
        return requests.post(Urls.COURIER_LOGIN, data=payload)

    @staticmethod
    @allure.step("Отправить запрос на удаление курьера с id={courier_id}")
    def delete_courier(courier_id):
        return requests.delete(f"{Urls.COURIER_DELETE}{courier_id}")
