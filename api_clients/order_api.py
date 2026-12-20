import allure
import requests

from data import Urls


class OrderApi:
    @staticmethod
    @allure.step("Отправить запрос на создание заказа")
    def create_order(payload):
        return requests.post(Urls.ORDERS, json=payload)

    @staticmethod
    @allure.step("Отправить запрос на получение списка заказов")
    def get_orders_list():
        return requests.get(Urls.ORDERS)
