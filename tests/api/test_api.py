# Автотести для REST API (tests/api/test_api.py)
# Тут ми навчимося тестувати GET, POST, DELETE запити через бібліотеку requests.
import requests
from backend import database

def test_api_health(base_url):
    # 1. Act: відправляємо GET-запит на перевірку здоров'я сервера
    response = requests.get(f"{base_url}/api/health", timeout=5)

    # 2. Assert: перевіряємо HTTP-статус 200 OK та тіло JSON
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert data["service"] == "Smash & Grill"

def test_get_full_menu(base_url):
    # 1. Act: запитуємо все меню без фільтрів
    response = requests.get(f"{base_url}/api/menu", timeout=5)

    # 2. Assert: перевіряємо статус 200 і що в меню є всі 8 страв із БД
    assert response.status_code == 200
    items = response.json()
    assert isinstance(items, list)
    assert len(items) == 8
    assert items[0]["price"] > 0


def test_get_menu_filtered(base_url):
    # 1. Фільтруємо тільки категорію "burgers"
    res_burgers = requests.get(
        f"{base_url}/api/menu",
        params={"category": "burgers"},
        timeout=5,
    )
    assert res_burgers.status_code == 200
    burgers = res_burgers.json()
    assert len(burgers) == 4
    assert all(item["category"] == "burgers" for item in burgers)

    # 2. Фільтруємо тільки гострі страви (spicy_only=True)
    res_spicy = requests.get(
        f"{base_url}/api/menu",
        params={"spicy_only": True},
        timeout=5,
    )
    assert res_spicy.status_code == 200
    spicy_items = res_spicy.json()
    assert len(spicy_items) == 3
    assert all(item["spicy"] is True for item in spicy_items)

def test_create_order_api_and_verify_in_db(base_url):
    # 1. Arrange: готуємо JSON-тіло нового замовлення
    payload = {
        "name": "Марія API Тест",
        "phone": "+380671112233",
        "address": "вул. Лесі Українки, 5",
        "items": "Техас BBQ Бекон Бургер x1",
        "total_price": 265,
        "promo_code": "",
    }

    # 2. Act: відправляємо POST-запит на створення замовлення
    res = requests.post(f"{base_url}/api/orders", json=payload, timeout=5)

    # 3. Assert (API): перевіряємо статус 201 Created та JSON-відповідь
    assert res.status_code == 201
    created = res.json()
    order_id = created["id"]
    assert created["name"] == "Марія API Тест"
    assert created["status"] == "Готується на грилі 🔥"

    # 4. Assert (DB): перевіряємо, що замовлення реально записалося в SQLite
    saved_in_db = database.get_order_by_id(order_id)
    assert saved_in_db is not None
    assert saved_in_db["phone"] == "+380671112233"
    assert saved_in_db["total_price"] == 265

    # 5. Cleanup: видаляємо тестове замовлення через DELETE-запит
    del_res = requests.delete(f"{base_url}/api/orders/{order_id}", timeout=5)
    assert del_res.status_code == 200
    assert database.get_order_by_id(order_id) is None

def test_get_nonexistent_order_returns_404(base_url):
    # 1. Act: запитуємо неіснуюче замовлення №99999
    res = requests.get(f"{base_url}/api/orders/99999", timeout=5)

    # 2. Assert: сервер має повернути 404 (а не 500 Internal Server Error) і зрозуміле повідомлення
    assert res.status_code == 404
    assert res.json()["detail"] == "Замовлення не знайдено"

def test_create_order_invalid_payload_returns_422(base_url):
    # 1. Arrange: спеціально ламаємо дані (немає phone, а total_price — текст замість числа)
    bad_payload = {
        "name": "Тест Помилки",
        "address": "вул. Тестова, 1",
        "items": "Бургер x1",
        "total_price": "не число",
    }

    # 2. Act: відправляємо зламаний JSON на сервер
    res = requests.post(f"{base_url}/api/orders", json=bad_payload, timeout=5)

    # 3. Assert: FastAPI + Pydantic мають відхилити запит зі статусом 422
    assert res.status_code == 422
    assert "detail" in res.json()