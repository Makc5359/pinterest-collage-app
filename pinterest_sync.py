# pinterest_sync.py
import os
import subprocess
import sys
from config import ALLOWED_EXTENSIONS

def download_board(board_url, folder):
    """
    Использует gallery-dl для скачивания всех изображений с доски Pinterest.
    Сохраняет с именами pin_{id}.{ext}.
    Пропускает уже существующие файлы.
    Возвращает количество загруженных изображений (приблизительное, по числу новых файлов).
    """
    if not os.path.isdir(folder):
        os.makedirs(folder, exist_ok=True)

    # Получаем список существующих файлов до начала, чтобы потом сравнить
    existing_files = set()
    for f in os.listdir(folder):
        if os.path.splitext(f)[1].lower() in ALLOWED_EXTENSIONS:
            existing_files.add(f)

    # Формат имени файла: pin_{id}.{extension}
    # gallery-dl использует {id} для ID пина и {extension} для расширения
    filename_format = os.path.join(folder, "pin_{id}.{extension}")

    cmd = [
        sys.executable, "-m", "gallery_dl",
        "--filename", filename_format,
        "--no-mtime",          # не устанавливать время модификации
        "--no-part",           # не использовать временные файлы .part
        board_url
    ]

    print(f"Запуск gallery-dl для {board_url}")
    print(f"Команда: {' '.join(cmd)}")
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
        if result.returncode != 0:
            print(f"gallery-dl завершился с ошибкой (код {result.returncode})")
            print("STDERR:", result.stderr)
            print("STDOUT:", result.stdout)
            return 0
        else:
            print("gallery-dl успешно завершил работу.")
            # Печатаем вывод для информации (можно закомментировать)
            # print(result.stdout)
    except subprocess.TimeoutExpired:
        print("gallery-dl превысил время ожидания (10 минут).")
        return 0
    except FileNotFoundError:
        print("Ошибка: gallery-dl не установлен. Выполните: pip install gallery-dl")
        return 0

    # Считаем, сколько новых файлов появилось
    new_files = 0
    for f in os.listdir(folder):
        if os.path.splitext(f)[1].lower() in ALLOWED_EXTENSIONS:
            if f not in existing_files:
                new_files += 1

    return new_files