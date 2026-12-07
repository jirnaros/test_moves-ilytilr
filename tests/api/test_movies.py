#test_movies.py
import pytest

def test_check_id_in_response_data(movie):
    assert "id" in movie, "Ключа вообще нет в ответе"
    assert movie["id"] is not None, "ID пустой или пустой ответ"

def test_create_movie_returns_sent_data(movie, movie_data):
    for key, value in movie_data.items():
        assert movie[key] == value, f"В поле {key}: Ожидали {value}, получили {movie[key]}"

@pytest.mark.parametrize("location", ["MSK", "SPB"])
def test_create_movie_with_location(location, movie_data, admin_api_manager):
    edited_movie_data = {**movie_data, "location": location}
    response = admin_api_manager.movies_api.create_movie(movie_data=edited_movie_data)
    movie_id = response.json()["id"]
    try:
        actual_location = response.json()["location"]
        assert actual_location == location, f"Ожидали location={location}, получили {actual_location}"
    finally:
        admin_api_manager.movies_api.delete_movie(movie_id=movie_id)

def test_create_movie_unauthenticated_user(movie_data, unauthenticated_api_manager):
    response = unauthenticated_api_manager.movies_api.create_movie(movie_data=movie_data, expected_status=401)
    resp_message = response.json()["message"]
    assert resp_message == "Unauthorized", f"Ожидали сообщение: Unauthorized, получили {resp_message}"

def test_create_movie_for_regular_user(movie_data, user_api_manager):
    response = user_api_manager.movies_api.create_movie(movie_data=movie_data, expected_status=403)
    resp_message = response.json()["message"]
    assert resp_message == "Forbidden resource", f"Ожидали сообщение: Forbidden resource, получили {resp_message}"
