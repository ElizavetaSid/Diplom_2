class URL:
    MAIN_URL = 'https://stellarburgers.education-services.ru/'
    
    #GET Получение данных об ингредиентах
    GETTING_INGREDIENT_DATA = (MAIN_URL+'api/ingredients')   
    
    # POST Создание заказа
    CREATE_ORDER = (MAIN_URL + 'api/orders') 

    # POST Восстановление и сброс пароля
    POST_PASSWORD_RECOVERY_AND_RESET = (MAIN_URL+'api/password/reset') 

    # POST Создание пользователя
    CREATE_USER = (MAIN_URL+'api/auth/register')

    # POST Авторизация и регистрация пользователя
    LOGIN_USER = (MAIN_URL+'api/auth/login')

    # GET Получение и обновление информации о пользователе
    GET_USER_INFO = (MAIN_URL+'api/auth/user')

    # DELETE Удаление пользователя
    DELETING_USER = (MAIN_URL+'api/auth/user')

    # GET получить все заказы
    GET_ALL_ORDERS = (MAIN_URL+'api/orders/all')

    # GET получить заказы конкретного пользователя
    GET_USER_ORDERS = (MAIN_URL+'api/orders')

    # POST Выход пользователя
    POST_LOGOUT_USER = (MAIN_URL+'api/auth/logout')

    # POST Обновление токена
    POST_REFRESH_TOKEN = (MAIN_URL+'api/auth/token')

    #PATCH Обновление информации о пользователе
    PATCH_UPDATE_USER_INFO = (MAIN_URL+'api/auth/user')
