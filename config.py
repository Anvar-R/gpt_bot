# config.py

import os

BOT_TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"

DB_PARAMS = {
    'dbname': 'your_db',
    'user': 'your_user',
    'password': 'your_pass',
    'host': 'localhost',
    'port': 5432
}

IMAGE_FOLDER = "images"
RESULT_FOLDER = "comparison_results"
HASH_SIZE = 8

# Создание папок при необходимости
os.makedirs(IMAGE_FOLDER, exist_ok=True)
os.makedirs(RESULT_FOLDER, exist_ok=True)
