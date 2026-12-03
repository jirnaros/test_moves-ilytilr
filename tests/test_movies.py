import requests
import pytest

from conftest import api_manager
from custom_requester.custom_requester import CustomRequester

session = requests.Session()
requester = CustomRequester(session=session, base_url="https://api.dev-cinescope.coconutqa.ru")

def test_movies():
    limit = 5
    genre_id = 10
    response = requester.send_request(
        method="GET",
        endpoint="/movies",
        params={"page": 1, "pageSize": limit, "genreId": genre_id},
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data["movies"]) > 0, "Список фильмов пуст"

    movies_dict_list = data["movies"]
    for movie in movies_dict_list:
        assert movie["genreId"] == genre_id, "Жанр айди не совпадает"

    assert len(movies_dict_list) <= limit, "Лимиты не сработали"

def test_undefined_movie_api(api_manager):
    with pytest.raises(AttributeError):
        response = api_manager.movies_api.get_all()
