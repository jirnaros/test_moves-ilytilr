#conftest.py
import pytest
import requests

from clients.api_manager import ApiManager
from utils.data_generator import DataGenerator
from config.admin_creds import ADMIN_EMAIL, ADMIN_PASSWORD


@pytest.fixture(scope="session")
def session():
    http_session = requests.Session()
    yield http_session
    http_session.close()

@pytest.fixture(scope="session")
def api_manager(session):
    return ApiManager(session)

@pytest.fixture(scope="function")
def test_user():
    password = DataGenerator.generate_random_password()
    test_user = {
            "email": DataGenerator.generate_random_email(),
            "fullName": DataGenerator.generate_random_name(),
            "password": password,
            "passwordRepeat": password,
            "roles": ["USER"]
        }
    return test_user

@pytest.fixture(scope="function")
def registered_user(test_user, api_manager):
    response = api_manager.auth_api.register_user(user_data=test_user).json()
    test_user["id"] = response["id"]
    return test_user

@pytest.fixture(scope="function")
def user_creds(registered_user):
    email = registered_user["email"]
    password = registered_user["password"]
    user_creds = (email, password)
    return user_creds

@pytest.fixture(scope="session")
def unauthenticated_api_manager():
    http_session = requests.Session()
    yield ApiManager(http_session)
    http_session.close()

@pytest.fixture(scope="function")
def authenticated_user(api_manager, test_user):
    response = api_manager.auth_api.register_user(test_user)
    email = test_user["email"]
    password = test_user["password"]
    user_creds = (email, password)
    api_manager.auth_api.authenticate(user_creds)
    test_user["id"] = response.json()["id"]
    yield test_user
    api_manager.auth_api._reset_headers()

@pytest.fixture(scope="function")
def users_factory(api_manager):
    def _make_user():
        password = DataGenerator.generate_random_password()
        user_data = {
            "email": DataGenerator.generate_random_email(),
            "fullName": DataGenerator.generate_random_name(),
            "password": password,
            "passwordRepeat": password,
            "roles": ["USER"]
        }
        response = api_manager.auth_api.register_user(user_data)
        user_data["id"] = response.json()["id"]
        return user_data
    return _make_user

@pytest.fixture(scope="session")
def admin_creds():
    return (ADMIN_EMAIL, ADMIN_PASSWORD)

@pytest.fixture(scope="function")
def admin_api_manager(admin_creds):
    http_session = requests.Session()
    manager = ApiManager(http_session)
    manager.auth_api.authenticate(admin_creds)
    yield manager
    http_session.close()