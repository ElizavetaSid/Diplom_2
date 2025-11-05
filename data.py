from generators import *

class ErrorMessage:
    USER_ALREADY_EXISTS = "User already exists"    
    REQUIRED_FIELD_MISSING = "Email, password and name are required fields"
    INVALID_CREDENTIALS = 'email or password are incorrect'   

    INGREDIENTS_REQUIRED = 'Ingredient ids must be provided'
    LOGGING_OUT = 'Successful logout'

    REQUEST_WITHOUT_AUTHORIZATION = 'You should be authorised'
    MAIL_THAT_IS_ALREADY_IN_USE = 'User with such email already exists'
    OK_TRUE = '{"ok":true}'


class DataForRegistration:
    data_user_valid = {
        "email": "bubura55@a.com",
        "password": "bubura99",
        "name": "LizaBub"
    }

    data_user_nonexistent_credentials = {
        "email": "nonexistent@example.com",
        "password": "wrongpassword123"
    }

    data_user_invalid_email = {
        "email": "invalid-email",
        "password": "1q2w3e4r"
    }

    data_user_invalid_password = {
        "email": "test@example.com",
        "password": "wrong_password"
    }

    data_user_registration = UserGenerator.generate_data_user()
    data_user_without_email = UserGenerator.generate_data_user_without_email()
    data_user_without_password = UserGenerator.generate_data_user_without_password()
    data_user_without_name = UserGenerator.generate_data_user_without_name()

class DataForOrder:
    # Тело запроса создания заказа
    order_data_with_ingredients_correct = {
        'ingredients': ['61c0c5a71d1f82001bdaaa6d', '61c0c5a71d1f82001bdaaa6f']
    }

    # Тело запроса для заказа без ингредиентов
    order_data_without_ingredients = {
        'ingredients': []
    }

    # Тело запроса для заказа с некорректным хешем ингредиентов
    order_data_with_invalid_hash = {
        "ingredients": ["61c0c5a71d1f82001bdaaa6z", "61c0c5a71d1f82001bdaaa6x"]
    }


