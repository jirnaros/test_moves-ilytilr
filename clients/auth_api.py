#auth_api.py
from config.base_urls import AUTH_BASE_URL
from custom_requester.custom_requester import CustomRequester

LOGIN_SUCCESS_STATUSES = (200, 201) #баг на стенде. принимает то 200, то 201
LOGIN = '/login'
REGISTER = '/register'
LOGOUT = '/logout'

class AuthApi(CustomRequester):
    def __init__(self, session):
        super().__init__(session=session, base_url=AUTH_BASE_URL)

    def register_user(self, user_data, expected_status=201, **kwargs):
        return self.send_request(
            method="POST",
            endpoint=REGISTER,
            data=user_data,
            expected_status=expected_status,
            **kwargs
        )

    def login_user(self, user_creds, expected_status=LOGIN_SUCCESS_STATUSES, **kwargs):
        login_data = {
            "email": user_creds[0],
            "password": user_creds[1]
        }
        return self.send_request(
            method="POST",
            endpoint=LOGIN,
            data=login_data,
            expected_status=expected_status,
            **kwargs
        )

    def logout_user(self, expected_status = 200, **kwargs):
        response = self.send_request(
            method="GET",
            endpoint=LOGOUT,
            expected_status=expected_status,
            **kwargs
        )
        self._reset_headers()
        return response

    def authenticate(self, user_creds):
        response = self.login_user(user_creds).json()
        if "accessToken" not in response:
            raise KeyError("token is missing")
        token = response["accessToken"]
        self._update_session_headers({"Authorization": "Bearer " + token})
        return response