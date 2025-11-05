import pytest
from data import *
from helpers import *
from generators import *

@pytest.fixture()
def get_access_token():
    user_create = RegistrationUser.register_user(DataForRegistration.data_user_registration)
    user_login = RegistrationUser.login_user(DataForRegistration.data_user_registration)
    
    yield user_login.get('access_token')

    if user_login.get('access_token'):
            RegistrationUser.delete_user(user_login['access_token'])