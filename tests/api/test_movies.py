#test_movies.py

def test_check_id_in_response_data(movie):
    assert "id" in movie, "Ключа вообще нет в ответе"
    assert movie["id"] is not None, "ID пустой или пустой ответ"

def test_create_movie_returns_sent_data(movie, movie_data):
    for key, value in movie_data.items():
        assert movie[key] == value, f"В поле {key}: Ожидали {value}, получили {movie[key]}"

#def test