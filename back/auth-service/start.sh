echo "Запуск приложения..."
uvicorn main.main:app --host 0.0.0.0 --port 8001 --reload