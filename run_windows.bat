@echo off
echo ========================================
echo   Random Collage App - Windows Launcher
echo ========================================
echo.

:: Проверяем наличие Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python не найден. Установите Python и добавьте в PATH.
    pause
    exit /b 1
)

:: Если есть виртуальное окружение, раскомментируйте
:: call venv\Scripts\activate

echo [INFO] Установка зависимостей...
pip install -r requirements.txt

echo [INFO] Запуск приложения...
python app.py

pause