import allure

from api_clients.order_api import OrderApi


@allure.feature("Список заказов")
class TestOrdersList:

    @allure.title("Получение списка заказов возвращает непустой список")
    def test_get_orders_list_returns_list(self):
        response = OrderApi.get_orders_list()

        assert response.status_code == 200
        assert "orders" in response.json()
        assert isinstance(response.json()["orders"], list)
