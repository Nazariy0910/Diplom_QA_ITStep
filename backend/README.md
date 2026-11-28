# Папка `backend/` — Серверна частина сайту (REST API + База даних)

У цій папці ми з нуля напишемо два файли:
1. **`database.py`** — підключення до бази даних **SQLite (`budmaister.db`)** та SQL-запити (`CREATE TABLE`, `INSERT`, `SELECT`, `DELETE`).
2. **`app.py`** — сервер на **FastAPI**, який роздає наш сайт із папки `../site` та відкриває ендпоінти REST API (`/api/health`, `/api/projects`, `/api/calculate`, `/api/leads`).
