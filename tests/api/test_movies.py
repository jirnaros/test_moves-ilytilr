#test_movies.py

def test_check_id_in_response_data(movie):
    assert "id" in movie, "Ключа вообще нет в ответе"
    assert movie["id"] is not None, "ID пустой или пустой ответ"
