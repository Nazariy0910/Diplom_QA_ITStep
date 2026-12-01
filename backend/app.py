# УРОК 2: Сервер та REST API на FastAPI (app.py)
# Тут ми створимо ендпоінти API та підключимо наш фронтенд із папки site/.
import os
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from backend import database

# Створюємо головний об'єкт вебсервера

app = FastAPI(title="Smash & Grill API", version="1.0.0")

# Гарантуємо, що при запуску сервера база даних і таблиці вже створені
database.init_db()


# Перший маршрут (endpoint) для перевірки, що сервер працює
@app.get("/api/health")
def health_check():
    return {"status": "ok", "service": "Smash & Grill"}

@app.get('/api/menu')
def get_menu(category: str | None = None, spicy_only: bool = False):
    return database.get_menu(category=category, spicy_only=spicy_only)

SITE_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "site")
app.mount("/", StaticFiles(directory=SITE_DIR, html=True), name="site")