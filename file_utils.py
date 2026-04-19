# file_utils.py
import os
import re
from PIL import Image
from config import ALLOWED_EXTENSIONS, THUMBNAIL_SIZE

def _extract_number(filename):
    """Извлекает число из имени файла вида category123.ext."""
    name = os.path.splitext(filename)[0]
    match = re.search(r'\d+$', name)
    if match:
        return int(match.group())
    return float('inf')

def get_next_filename(folder, category):
    existing = []
    prefix = category
    for f in os.listdir(folder):
        name, ext = os.path.splitext(f)
        if name.startswith(prefix) and name[len(prefix):].isdigit():
            existing.append(int(name[len(prefix):]))
    next_num = max(existing) + 1 if existing else 1
    return f"{prefix}{next_num}"

def allowed_file(filename):
    return '.' in filename and os.path.splitext(filename)[1].lower() in ALLOWED_EXTENSIONS

def save_uploaded_file(file, folder, category):
    if not allowed_file(file.filename):
        return None
    ext = os.path.splitext(file.filename)[1].lower()
    new_name = get_next_filename(folder, category) + ext
    save_path = os.path.join(folder, new_name)
    file.save(save_path)
    create_thumbnail(save_path)
    return new_name

def create_thumbnail(image_path):
    thumb_dir = os.path.join(os.path.dirname(image_path), ".thumbnails")
    os.makedirs(thumb_dir, exist_ok=True)
    thumb_path = os.path.join(thumb_dir, os.path.basename(image_path))
    try:
        img = Image.open(image_path)
        img.thumbnail(THUMBNAIL_SIZE, Image.Resampling.LANCZOS)
        img.save(thumb_path)
    except Exception:
        pass

def get_thumbnail_path(folder, filename):
    thumb_dir = os.path.join(folder, ".thumbnails")
    return os.path.join(thumb_dir, filename)

def list_images(folder):
    if not os.path.isdir(folder):
        return []
    files = []
    for f in os.listdir(folder):
        ext = os.path.splitext(f)[1].lower()
        if ext in ALLOWED_EXTENSIONS:
            files.append(f)
    return sorted(files, key=_extract_number)

def delete_image(folder, filename):
    filepath = os.path.join(folder, filename)
    thumbpath = get_thumbnail_path(folder, filename)
    if os.path.exists(filepath):
        os.remove(filepath)
    if os.path.exists(thumbpath):
        os.remove(thumbpath)

def renumber_images(folder, category):
    """Переименовывает все изображения в папке, чтобы номера шли по порядку с 1."""
    if not os.path.isdir(folder):
        return
    images = []
    for f in os.listdir(folder):
        ext = os.path.splitext(f)[1].lower()
        if ext in ALLOWED_EXTENSIONS:
            images.append(f)
    images.sort(key=_extract_number)

    for idx, old_name in enumerate(images, start=1):
        ext = os.path.splitext(old_name)[1].lower()
        new_name = f"{category}{idx}{ext}"
        if old_name == new_name:
            continue
        old_path = os.path.join(folder, old_name)
        new_path = os.path.join(folder, new_name)
        os.rename(old_path, new_path)
        old_thumb = get_thumbnail_path(folder, old_name)
        new_thumb = get_thumbnail_path(folder, new_name)
        if os.path.exists(old_thumb):
            os.rename(old_thumb, new_thumb)