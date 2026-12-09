Python 3.11+;
pip install -r requirements.txt;
скопировать .env.example в .env и заполнить ADMIN_EMAIL и ADMIN_PASSWORD;
pytest tests/api;
список найденных багов (price=-1 даёт 201, GET /movies/{не число} даёт 500, /login то 200, то 201).