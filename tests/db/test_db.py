import random
from backend import database


# 1. Перевірка стартових даних у базі (замовлення №101)
def test_initial_orders_exist():
    # 1. Arrange (Підготовка): перестворюємо чисту базу зі стартовими даними
    database.init_db(reset=True)

    # 2. Act (Дія): дістаємо список усіх замовлень і окремо замовлення #101
    all_orders = database.get_all_orders()
    order_101 = database.get_order_by_id(101)

    # 3. Assert (Перевірка): звіряємо кількість і поля
    assert len(all_orders) >= 3
    assert order_101 is not None
    assert order_101["name"] == "Олександр"
    assert order_101["total_price"] == 345


# 2. Перевірка створення та видалення випадкового замовлення (INSERT + SELECT + DELETE)
def test_create_and_delete_random_order():
    # 1. Arrange: готуємо базу та генеруємо випадкову ціну від 200 до 900 грн
    database.init_db(reset=True)
    random_price = random.randint(200, 900)

    # 2. Act: створюємо будь-яке нове замовлення
    created = database.create_order(
        name="Тестовий Клієнт",
        phone="+380509998877",
        address="вул. Франка, 12",
        items="Діабло Халапеньйо Смеш x2",
        total_price=random_price,
        promo_code="BURGER20",
    )
    new_id = created["id"]

    # 3. Assert: перевіряємо, що замовлення реально з'явилося в базі
    saved = database.get_order_by_id(new_id)
    assert saved is not None
    assert saved["id"] == new_id
    assert saved["name"] == "Тестовий Клієнт"
    assert saved["total_price"] == random_price
    assert saved["status"] == "Готується на грилі 🔥"

    # 4. Cleanup: видаляємо тестове замовлення і перевіряємо, що воно зникло
    assert database.delete_order(new_id) is True
    assert database.get_order_by_id(new_id) is None


# 3. Перевірка оновлення статусу замовлення (UPDATE)
def test_update_order_status():
    database.init_db(reset=True)

    updated = database.update_order_status(101, "Доставлено ✅")
    assert updated is True

    order_101 = database.get_order_by_id(101)
    assert order_101["status"] == "Доставлено ✅"


# 4. Перевірка пошуку замовлень за номером телефону (SELECT WHERE phone)
def test_get_orders_by_phone():
    database.init_db(reset=True)

    orders = database.get_orders_by_phone("+380672223344")
    assert len(orders) == 1
    assert orders[0]["id"] == 102
    assert orders[0]["name"] == "Марія"


# 5. Негативна перевірка: неіснуюче замовлення
def test_nonexistent_order_negative():
    database.init_db(reset=True)

    assert database.get_order_by_id(99999) is None
    assert database.delete_order(99999) is False
    assert database.update_order_status(99999, "Доставлено ✅") is False

def test_order_fields_integrity():
    database.init_db(reset=True)
    orders = database.get_all_orders()
    
    for order in orders:
        assert order["name"] is not None and len(order["name"].strip()) > 0
        assert order["phone"] is not None and len(order["phone"].strip()) >= 10
        assert order["address"] is not None and len(order["address"].strip()) > 0
        assert order["items"] is not None and len(order["items"].strip()) > 2
        assert isinstance(order["total_price"], int) and order["total_price"] > 0
        assert order["status"] in ["Готується на грилі 🔥", "Кур’єр вже в дорозі 🛵", "Доставлено ✅"]