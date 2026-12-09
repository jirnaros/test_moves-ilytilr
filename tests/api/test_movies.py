#test_movies.py
import random

import pytest
from utils.data_generator import DataGenerator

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

def test_get_movie_by_id_without_auth(movie, movie_data, unauthenticated_api_manager):
    movie_id = movie["id"]
    response = unauthenticated_api_manager.movies_api.get_movie_with_id(movie_id=movie_id)
    response_data = response.json()
    assert response_data["id"] == movie_id
    for key, value in movie_data.items():
        assert response_data[key] == value, f"В поле {key} ожидали: {value}, получили {response_data[key]}"

def test_get_nonexistent_movie(deleted_movie_id, unauthenticated_api_manager):
    response_data = unauthenticated_api_manager.movies_api.get_movie_with_id(movie_id=deleted_movie_id, expected_status=404).json()
    assert response_data["message"] == "Фильм не найден", f"Получили сообщение {response_data['message']}, а ожидали: Фильм не найден"

def test_delete_movie(movie_data, admin_api_manager):
    created_movie_data = admin_api_manager.movies_api.create_movie(movie_data=movie_data).json()
    movie_id = created_movie_data["id"]
    delete_response_data = admin_api_manager.movies_api.delete_movie(movie_id=movie_id).json()
    assert delete_response_data["id"] == movie_id, f"Ожидали, что удалится фильм {movie_id}, а удалился {delete_response_data['id']}"
    response = admin_api_manager.movies_api.get_movie_with_id(movie_id=movie_id, expected_status=404)
    response_data = response.json()
    assert response_data["message"] == "Фильм не найден", f"Ожидали сообщение: Фильм не найден. А получили: {response_data['message']}"

def test_edit_created_movie(movie, movie_data, admin_api_manager):
    movie_id = movie["id"]
    new_movie_name = DataGenerator.generate_random_movie_name()
    update_data = {"name": new_movie_name}
    expected_data = {**movie_data, "name": new_movie_name}
    admin_api_manager.movies_api.edit_movie(movie_id=movie_id, movie_data=update_data)
    response_data = admin_api_manager.movies_api.get_movie_with_id(movie_id=movie_id).json()
    for key, value in expected_data.items():
        assert response_data[key] == value, f"Поле {key}: ожидалось {value}, получили {response_data[key]}"

@pytest.mark.parametrize("page_size", [1, 5, 10])
def test_get_movie_with_page_size(page_size, unauthenticated_api_manager):
    params = {"pageSize": page_size}
    response_data = unauthenticated_api_manager.movies_api.get_movies(params=params).json()
    important_keys = ["movies", "count", "page", "pageSize", "pageCount"]
    for key in important_keys:
        assert key in response_data, f"Ожидалось наличие ключа {key}"
    assert len(response_data["movies"]) <= params["pageSize"], f"Вернулось {len(response_data['movies'])} фильмов при ограничении в {params['pageSize']}"
    assert response_data["pageSize"] == page_size, f"Ожидалось, что размер страницы равен: {page_size}, оказалось: {response_data['pageSize']}"

@pytest.mark.parametrize("locations", [["MSK"], ["SPB"], ["MSK", "SPB"]])
def test_get_movies_filter_by_location(locations, unauthenticated_api_manager):
    params = {"locations": locations}
    response_data = unauthenticated_api_manager.movies_api.get_movies(params=params).json()
    movies = response_data["movies"]
    assert movies, "Список фильмов пуст"
    for movie in movies:
        assert movie["location"] in locations, f"Фильм {movie['id']}: location {movie['location']}, ожидали одну из {locations}"

@pytest.mark.parametrize("page_size", [10, 20])
def test_get_empty_page(page_size, unauthenticated_api_manager):
    params = {"pageSize": page_size}
    first_page_data = unauthenticated_api_manager.movies_api.get_movies(params=params).json()
    page = first_page_data["pageCount"] + 1
    empty_page_params = {**params, "page": page}
    empty_page_data = unauthenticated_api_manager.movies_api.get_movies(params=empty_page_params).json()
    assert empty_page_data["movies"] == [], f"Страница {page}. Ожидали пустой список фильмов, получили {len(empty_page_data['movies'])} фильмов в ответе"
    assert empty_page_data["page"] == page, f"Страница не совпала. Получили {empty_page_data['page']}, ожидали {page}"

def test_edit_deleted_movie(deleted_movie_id, admin_api_manager, movie_data):
    response = admin_api_manager.movies_api.edit_movie(movie_id=deleted_movie_id, movie_data=movie_data, expected_status=404)
    assert response.json()["message"] == "Фильм не найден", f"Ожидали сообщение Фильм не найден, получили {response.json()['message']}"

def test_delete_deleted_movie(deleted_movie_id, admin_api_manager):
    response = admin_api_manager.movies_api.delete_movie(movie_id=deleted_movie_id, expected_status=404)
    response_data = response.json()
    assert response_data["message"] == "Фильм не найден", f"Сообщение 'Фильм не найден', получили {response_data['message']}"

def test_delete_movie_without_token(movie, unauthenticated_api_manager):
    movie_id = movie["id"]
    response_data = unauthenticated_api_manager.movies_api.delete_movie(movie_id=movie_id, expected_status=401).json()
    assert response_data["message"] == "Unauthorized", f"Ожидали ответ: Unauthorized, получили {response_data['message']}"

def test_delete_movie_without_rights(movie, user_api_manager):
    movie_id = movie["id"]
    response_data = user_api_manager.movies_api.delete_movie(movie_id=movie_id, expected_status=403).json()
    assert response_data["message"] == "Forbidden resource", f"Ожидали: Forbidden resource, получили: {response_data['message']}"

def test_edit_movie_without_token(movie, movie_data, unauthenticated_api_manager):
    movie_id = movie["id"]
    response_data = unauthenticated_api_manager.movies_api.edit_movie(movie_id=movie_id, movie_data=movie_data, expected_status=401).json()
    assert response_data["message"] == "Unauthorized", f"Ожидали ответ: Unauthorized, получили {response_data['message']}"

def test_edit_movie_without_rights(movie, movie_data, user_api_manager):
    movie_id = movie["id"]
    response_data = user_api_manager.movies_api.edit_movie(movie_id=movie_id, movie_data=movie_data, expected_status=403).json()
    assert response_data["message"] == "Forbidden resource", f"Ожидали: Forbidden resource, получили: {response_data['message']}"

@pytest.mark.parametrize("field, bad_value", [
    ("location", "NSK"),
    ("name", "")],
    ids=["another_city", "empty_field"]
                         )
def test_create_movie_with_invalid_data(movie_data, field, bad_value, admin_api_manager):
    invalid_movie_data = {**movie_data, field: bad_value}
    response_data = admin_api_manager.movies_api.create_movie(movie_data=invalid_movie_data, expected_status=400).json()
    assert field in response_data["message"][0], f"Поле message не содержит {field}"

@pytest.mark.xfail(reason="Баг: POST /movies принимает отрицательную цену и возвращает 201")
def test_create_movie_with_negative_price(movie_data, admin_api_manager):
    invalid_movie_data = {**movie_data, "price": -1}
    response = admin_api_manager.movies_api.create_movie(movie_data=invalid_movie_data, expected_status=(201, 400))
    if response.status_code == 201:
        admin_api_manager.movies_api.delete_movie(movie_id=response.json()["id"])
    assert response.status_code == 400, "Сервер принял отрицательную цену, что считается багом"

def test_create_movie_without_name(movie_data, admin_api_manager):
    movie_data.pop("name")
    response = admin_api_manager.movies_api.create_movie(movie_data=movie_data, expected_status=(201, 400))
    response_data = response.json()
    if response.status_code == 201:
        admin_api_manager.movies_api.delete_movie(movie_id=response_data["id"])
    assert response.status_code == 400, "Сервер принял фильм без поля с названием"
    assert "name" in response_data["message"][0]


