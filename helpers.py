import requests
from data import *
from generators import *
from url import *
import json

class RegistrationUser:
 
    @staticmethod
    def register_user(data):
        headers = {'Content-Type': 'application/json'}
        data_json = json.dumps(data)
        response = requests.post(f'{URL.CREATE_USER}', headers=headers, data=data_json)
        try:
            response_json = response.json() if response.text else {}
        except:
            response_json = {}

        return {
            'response_text': response.text,
            'response_status_code': response.status_code,
            'response_json': response_json
        }

    @staticmethod
    def login_user(data):
        headers = {'Content-Type': 'application/json'}
        data_json = json.dumps(data)
        response = requests.post(URL.LOGIN_USER, headers=headers, data=data_json)

        try:
            response_json = response.json() if response.text else {}
        except:
            response_json = {}

        return {
            'id': str(response_json.get('id', '')) if response_json else '',
            'response_text': response.text,
            'response_status_code': response.status_code,
            'response_json': response_json,
            'access_token': response_json.get('accessToken') if response_json else None
        }
    
    @staticmethod
    def delete_user(access_token):
        headers = {
            'Content-Type': 'application/json',
            'Authorization': access_token
        }
        response = requests.delete(f'{URL.GET_USER_INFO}', headers=headers)
        return {
            'response_text': response.text,
            'response_status_code': response.status_code
        }
    
class OrderCreate:
    @staticmethod
    def create_order(data, access_token=None):
        headers = {'Content-Type': 'application/json'}
        if access_token:
            headers['Authorization'] = access_token

        data_json = json.dumps(data)
        response = requests.post(f'{URL.CREATE_ORDER}', headers=headers, data=data_json)
        response_json = {}
        if response.text:
            try:
                response_json = response.json()
            except:
                response_json = {}

        return {
            'response_text': response.text,
            'response_status_code': response.status_code,
            'response_json': response_json
        }