import allure
import requests

from data import Urls


@allure.feature("Список заказов")
class TestOrdersList:

    @allure.title("Получение списка заказов возвращает непустой список")
    def test_get_orders_list_returns_list(self):
        response = requests.get(Urls.ORDERS)

        assert response.status_code == 200
        assert "orders" in response.json()
        assert isinstance(response.json()["orders"], list)
