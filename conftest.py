# Файл фікстур PyTest (conftest.py)
# Тут ми поступово додамо фікстури для підключення до БД SQLite, запуску API та браузера Selenium.
import pytest
from backend import database

@pytest.fixture
def fresh_db(tmp_path, monkeypatch): # Створюємо шлях до тимчасового файлу БД, який pytest сам видалить після тесту
    
    test_db_path = tmp_path / "test_smashgrill.db" # Тимчасово підміняємо DB_PATH у модулі database на цей тестовий файл
    monkeypatch.setattr(database, "DB_PATH", str(test_db_path)) # Ініціалізуємо таблиці та стартові дані (8 страв + замовлення 101-103)
    
    database.init_db()
    return test_db_path