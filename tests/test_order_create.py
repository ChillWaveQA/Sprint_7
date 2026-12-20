import allure
import pytest

from api_clients.order_api import OrderApi
from data import OrderData


@allure.feature("Создание заказа")
class TestOrderCreate:

    @allure.title("Создание заказа с различными вариантами цвета: {color_payload}")
    @pytest.mark.parametrize("color_payload", [
        {"color": ["BLACK"]},
        {"color": ["GREY"]},
        {"color": ["BLACK", "GREY"]},
        {}
    ])
    def test_create_order_with_different_colors(self, color_payload):
        payload = {**OrderData.get_base_order(), **color_payload}

        response = OrderApi.create_order(payload)

        assert response.status_code == 201
        assert "track" in response.json()
        assert isinstance(response.json()["track"], int)
