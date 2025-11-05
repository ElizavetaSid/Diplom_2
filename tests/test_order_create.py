#c авторизацией;
#без авторизации;
#с ингредиентами;
#без ингредиентов;
#с неверным хешем ингредиентов.

import allure
from data import *
from helpers import *
from generators import *


class TestOrderCreate:
    @allure.title('Тест на создание заказа с авторизацией и выбором ингредиентов')
    def test_create_order_with_auth_and_ingredients_success(self, get_access_token):
        with allure.step('Получить access token из фикстуры'):
            access_token = get_access_token

        with allure.step('Подготовить данные заказа с ингредиентами'):
            order_data = DataForOrder.order_data_with_ingredients_correct

        with allure.step('Отправить POST-Запрос на создание заказа с авторизацией'):
            response = OrderCreate.create_order(order_data, access_token)

        with allure.step('Проверяем статус код 200 успешного создания заказа'):
            assert response['response_status_code'] == 200

        with allure.step('Проверяем флаг success в ответе'):
            assert response['response_json']['success'] is True

        with allure.step('Проверяем наличие номера заказа в ответе'):
            order_number = response['response_json']['order']['number']
            assert order_number is not None

        with allure.step('Проверяем наличие имени заказа в ответе'):
            order_name = response['response_json']['order']['name']
            assert order_name is not None

    @allure.title('Тест на создание заказа без авторизации - это считается багом?')
    def test_create_order_without_auth(self):
        with allure.step('Подготавливаем данные заказа с ингредиентами'):
            order_data = DataForOrder.order_data_with_ingredients_correct

        with allure.step('Отправляем POST-Запрос на создание заказа без авторизации'):
            response = OrderCreate.create_order(order_data)

        with allure.step('Проверяем по документации: должен быть код 401'):
            assert response['response_status_code'] == 401

        with allure.step('Проверяем что заказ НЕ создается без авторизации'):
            assert response['response_json']['success'] is False

    @allure.title('Тест на создание заказа без ингредиентов')
    def test_create_order_without_ingredients(self, get_access_token):
        with allure.step('Получаем access token из фикстуры'):
            access_token = get_access_token

        with allure.step('Подготавливаем данные для заказа без ингредиентов'):
            order_data = DataForOrder.order_data_without_ingredients

        with allure.step('Отправить POST-Запрос на создание заказа без ингредиентов'):
            response = OrderCreate.create_order(order_data, access_token)

        with allure.step('Проверить статус код ошибки 400'):
            assert response['response_status_code'] == 400

        with allure.step('Проверяем флаг success в ответе'):
            assert response['response_json']['success'] is False

        with allure.step('Проверить сообщение об ошибке'):
            error_message = response['response_json']['message']
            assert error_message == ErrorMessage.INGREDIENTS_REQUIRED

    @allure.title('Тест на создание заказа с неверным хешем ингредиентов')
    def test_create_order_with_invalid_ingredient_hash(self, get_access_token):
        with allure.step('Получить access token из фикстуры'):
            access_token = get_access_token

        with allure.step('Подготовить данные заказа с неверными хешами ингредиентов'):
            order_data = DataForOrder.order_data_with_invalid_hash

        with allure.step('Отправить POST-запрос на создание заказа с неверными ингредиентами'):
            response = OrderCreate.create_order(order_data, access_token)

        with allure.step('Проверить статус код ответа 500'):
            assert response['response_status_code'] == 500

        with allure.step('Зафиксировать что API возвращает HTML вместо JSON при ошибке 500'):
            # API возвращает HTML страницу с ошибкой вместо JSON
            allure.attach(
                "При ошибке 500 API возвращает HTML вместо JSON:\n" + response['response_text'],
                name="500 Error Response",
                attachment_type=allure.attachment_type.TEXT
            )