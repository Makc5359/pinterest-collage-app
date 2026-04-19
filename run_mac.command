#!/bin/bash
echo "========================================"
echo "  Random Collage App - macOS Launcher"
echo "========================================"

# Проверка Python
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python3 не найден. Установите Python."
    exit 1
fi

# Активация виртуального окружения (если есть)
# source venv/bin/activate

echo "[INFO] Установка зависимостей..."
pip3 install -r requirements.txt

echo "[INFO] Запуск приложения..."
python3 app.py