# config.py
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_DIR = os.path.join(BASE_DIR, "static")

# Внутренние ключи папок (английские) и пути к ним
FOLDERS = {
    "poses": os.path.join(STATIC_DIR, "poses"),
    "models": os.path.join(STATIC_DIR, "models"),
    "phots": os.path.join(STATIC_DIR, "phots"),
    "loca": os.path.join(STATIC_DIR, "loca"),
    "colors": os.path.join(STATIC_DIR, "colors"),
}

# Отображаемые русские названия
FOLDER_DISPLAY_NAMES = {
    "poses": "Поза",
    "models": "Одежда",
    "phots": "Фото",
    "loca": "Локация",
    "colors": "Цветовая гамма",
}

# Ссылки на доски Pinterest для синхронизации
PINTEREST_BOARDS = {
    "poses": "https://ru.pinterest.com/spagetoss/позы-сайт/",
    "models": "https://ru.pinterest.com/spagetoss/образы-сайт/",
    "phots": "https://ru.pinterest.com/spagetoss/всякое-сайт/",
    "loca": "https://ru.pinterest.com/spagetoss/места-сайт/",
    "colors": "https://ru.pinterest.com/spagetoss/цвета-сайт/",
}

THUMBNAIL_SIZE = (200, 200)
COLLAGE_SIZE = (1200, 1200)   # Квадратный коллаж
GRID = (3, 2)                  # 3 колонки, 2 строки = 6 ячеек (5 изображений + 1 серая)
ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".gif", ".bmp"}

# Создаём папки, если их нет
for folder in FOLDERS.values():
    os.makedirs(folder, exist_ok=True)