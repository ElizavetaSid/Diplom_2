#создать уникального пользователя;
#создать пользователя, который уже зарегистрирован;
#создать пользователя и не заполнить одно из обязательных полей

import pytest
import allure
from generators import UserGenerator
from helpers import RegistrationUser
from data import DataForRegistration, ErrorMessage



class TestUserCreation:

    allure.title("Тест успешного создания уникального пользователя")
    def test_success_create_unique_user(self):
        with allure.step('Генерируем данные для нового пользователя'):
            user_data = UserGenerator.generate_data_user()

        with allure.step('Отправляем POST-запрос на создание пользователя'):
            create_response = RegistrationUser.register_user(user_data)

        with allure.step('Проверить статус код ответа при создании пользователя'):
            assert create_response['response_status_code'] == 200

        with allure.step('Удаляем созданного пользователя'):
            if create_response.get('access_token'):
                RegistrationUser.delete_user(create_response['access_token'])

    allure.title('Тест создания пользователя, который уже зарегистрирован')
    def test_create_duplicate_user(self):
        with allure.step('Создаем первого пользователя'):
            first_user_data = UserGenerator.generate_data_user()
            first_response = RegistrationUser.register_user(first_user_data)
            assert first_response['response_status_code'] == 200

        with allure.step('Отправляем повторный запрос на создание пользователя с теми же данными'):
            duplicate_response = RegistrationUser.register_user(first_user_data)

        with allure.step('Проверяем статус код ошибки 403'):
            assert duplicate_response['response_status_code'] == 403

        with allure.step('Проверить сообщение об ошибке существующего пользователя'):
            assert ErrorMessage.USER_ALREADY_EXISTS in duplicate_response['response_text']

        with allure.step('Удаляем созданного пользователя'):
            login_response = RegistrationUser.login_user(first_user_data)
            if login_response.get('access_token'):
                RegistrationUser.delete_user(login_response['access_token'])

    allure.title('Тест создания пользователя без обязательных полей')
    @pytest.mark.parametrize('user_data, missing_field', [
        (DataForRegistration.data_user_without_email, 'email'),
        (DataForRegistration.data_user_without_password, 'password'),
        (DataForRegistration.data_user_without_name, 'name'),
    ])
    def test_create_user_missing_field(self, user_data, missing_field):
        with allure.step(f'Отправляем запрос на создание пользователя без поля {missing_field}'):
            response = RegistrationUser.register_user(user_data)

        with allure.step(f'Проверить статус код ошибки 403'):
            assert response['response_status_code'] == 403

        with allure.step(f'Проверить сообщение об ошибки обязательных полей'):
            assert ErrorMessage.REQUIRED_FIELD_MISSING in response['response_text']