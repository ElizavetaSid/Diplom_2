#вход под существующим пользователем;
#вход с неверным логином и паролем.

import allure
from data import *
from helpers import * 
from generators import *


class TestUserLogin:
    @allure.title('Успешно залогиниться под созданным пользователем')
    def test_login_create_user_success(self):
        with allure.step('Использовать конкретные валидные данные из data.py'):
            valid_data = DataForRegistration.data_user_valid

        with allure.step('Отправить запрос на авторизацию с валидными данными'):
            login_response = RegistrationUser.login_user(valid_data)

        with allure.step('Проверить статус код успешной авторизации'):
            assert login_response['response_status_code'] == 200

        with allure.step('Проверить флаг success в ответе'):
            assert login_response['response_json']['success'] is True           

    @allure.title('Залогиниться данными несуществующего пользователя')
    def test_login_with_nonexistent_credentials_fails(self):
        with allure.step('Использовать данные несуществующего пользователя из data.py'):
            nonexistent_data = DataForRegistration.data_user_nonexistent_credentials

        with allure.step('Отправить запрос на авторизацию с несуществующими данными'):
            response = RegistrationUser.login_user(nonexistent_data)

        with allure.step('Проверить статус код ошибки 401'):
            assert response['response_status_code'] == 401

        with allure.step('Проверить сообщение об ошибке неверных учетных данных'):
            assert ErrorMessage.INVALID_CREDENTIALS in response['response_text']

        with allure.step('Проверить флаг success в ответе'):
            assert response['response_json']['success'] is False

    @allure.title('Залогиниться с неверным паролем')
    def test_login_with_invalid_password(self):
        with allure.step('Использовать данные с невалидным паролем из data.py'):
            invalid_data = DataForRegistration.data_user_invalid_password

        with allure.step('Отправить запрос на авторизацию с невалидным паролем'):
            response = RegistrationUser.login_user(invalid_data)

        with allure.step('Проверить статус код ошибки 401'):
            assert response['response_status_code'] == 401

        with allure.step('Проверить сообщение об ошибке неверных учетных данных'):
            assert ErrorMessage.INVALID_CREDENTIALS in response['response_text']

        with allure.step('Проверить флаг success в ответе'):
            assert response['response_json']['success'] is False

    @allure.title('Залогиниться с неверным e-mail')
    def test_login_with_invalid_email(self):
        with allure.step('Использовать данные с невалидным форматом email из data.py'):
            invalid_data = DataForRegistration.data_user_invalid_email

        with allure.step('Отправить запрос на авторизацию с невалидным email'):
            response = RegistrationUser.login_user(invalid_data)

        with allure.step('Проверить статус код ошибки 401'):
            assert response['response_status_code'] == 401

        with allure.step('Проверить сообщение об ошибке неверных учетных данных'):
            assert ErrorMessage.INVALID_CREDENTIALS in response['response_text']

        with allure.step('Проверить флаг success в ответе'):
            assert response['response_json']['success'] is False