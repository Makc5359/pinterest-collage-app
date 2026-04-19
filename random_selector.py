# random_selector.py
import os
import random
from config import FOLDERS, ALLOWED_EXTENSIONS

def get_random_image(category):
    folder = FOLDERS.get(category)
    if not folder or not os.path.isdir(folder):
        return None
    files = [
        f for f in os.listdir(folder)
        if os.path.splitext(f)[1].lower() in ALLOWED_EXTENSIONS
    ]
    if not files:
        return None
    return os.path.join(folder, random.choice(files))