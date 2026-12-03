#test_auth.py

class TestAuth:
    def test_register_user(self, test_user, api_manager):
        response = api_manager.auth_api.register_user(user_data=test_user)
        response_data = response.json()
        assert response_data["email"] == test_user["email"]
        assert "id" in response_data
        assert "USER" in response_data["roles"]

    def test_registered_and_login_user(self, registered_user, api_manager):
        login_data = {
            "email": registered_user["email"],
            "password": registered_user["password"]
        }
        response = api_manager.auth_api.login_user(login_data)
        response_data = response.json()

        assert "accessToken" in response_data
        assert response_data["user"]["email"] == registered_user["email"]



