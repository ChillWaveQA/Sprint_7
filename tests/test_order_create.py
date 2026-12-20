import allure
import pytest
import requests

from data import OrderData, Urls


@allure.feature("Создание заказа")
class TestOrderCreate:

    @allure.title("Создание заказа с различными вариантами цвета: {color}")
    @pytest.mark.parametrize("color", [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []
    ])
    def test_create_order_with_different_colors(self, color):
        payload = OrderData.get_base_order()
        if color:
            payload["color"] = color

        response = requests.post(Urls.ORDERS, json=payload)

        assert response.status_code == 201
        assert "track" in response.json()
        assert isinstance(response.json()["track"], int)
