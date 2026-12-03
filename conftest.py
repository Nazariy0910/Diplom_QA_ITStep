# Файл фікстур PyTest (conftest.py)
# Тут ми поступово додамо фікстури для підключення до БД SQLite, запуску API та браузера Selenium.
import pytest
import allure
import socket, threading, time, requests, uvicorn
import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from backend.app import app
from backend import database

@pytest.fixture
def fresh_db(tmp_path, monkeypatch): # Створюємо шлях до тимчасового файлу БД, який pytest сам видалить після тесту
    
    test_db_path = tmp_path / "test_smashgrill.db" # Тимчасово підміняємо DB_PATH у модулі database на цей тестовий файл
    monkeypatch.setattr(database, "DB_PATH", str(test_db_path)) # Ініціалізуємо таблиці та стартові дані (8 страв + замовлення 101-103)
    
    database.init_db()
    return test_db_path

def _is_port_open(host: str, port: int) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(0.5)
        return s.connect_ex((host, port)) == 0


@pytest.fixture(scope="session")
def base_url() -> str:
    """Автоматично піднімає FastAPI-сервер у фоні на час усіх API та UI тестів."""
    host = "127.0.0.1"
    port = 8000
    url = f"http://{host}:{port}"

    if not _is_port_open(host, port):
        config = uvicorn.Config(app, host=host, port=port, log_level="warning")
        server = uvicorn.Server(config)
        thread = threading.Thread(target=server.run, daemon=True)
        thread.start()

        # Чекаємо, поки сервер відповість 200 OK
        for _ in range(30):
            try:
                if requests.get(f"{url}/api/health", timeout=0.5).status_code == 200:
                    break
            except Exception:
                time.sleep(0.2)

    return url

@pytest.fixture(scope="function")
def driver(request):
    """Відкриває браузер Chrome перед кожним UI-тестом і закриває після нього."""
    options = Options()
    # Якщо задати HEADLESS=1 (наприклад, у GitHub Actions CI), Chrome працюватиме без вікна
    if os.environ.get("HEADLESS", "0") == "1" or os.environ.get("CI"):
        options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1440,900")

    drv = webdriver.Chrome(options=options)
    yield drv

    # Якщо тест впав — автоматично прикріплюємо скріншот у звіт Allure
    if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
        try:
            allure.attach(
                drv.get_screenshot_as_png(),
                name="screenshot_on_failure",
                attachment_type=allure.attachment_type.PNG,
            )
        except Exception:
            pass

    drv.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)