#test_user.py
import pytest
import requests


def test_get_unauthenticated_user_info(unauthenticated_api_manager, registered_user):
    response = unauthenticated_api_manager.user_api.get_user_info(
        user_id=registered_user["id"],
        expected_status=401
    )
    assert response.json()["message"] == "Unauthorized"

def test_admin_can_get_user_info(registered_user, admin_api_manager): #test_get_authenticated_user_info
    response = admin_api_manager.user_api.get_user_info(user_id=registered_user["id"])
    response_data = response.json()
    assert response_data["email"] == registered_user["email"], "Почта не совпадает"
    assert response_data["id"] == registered_user["id"], "ID не совпадает"

def test_register_timeout(api_manager, test_user):
    with pytest.raises(requests.exceptions.Timeout):
        api_manager.auth_api.register_user(test_user, timeout=0.001)

def test_create_and_delete_three_users(admin_api_manager, users_factory):
    n = 3
    users_id = []
    for _ in range(n):
        users_id.append(users_factory()["id"])
    id1, id2, id3 = users_id

    delete_responses = admin_api_manager.user_api.delete_users(id1, id2, id3)
    for response in delete_responses:
        assert response.status_code == 200
    assert len(delete_responses) == n