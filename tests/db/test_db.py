#3: Автотести для Бази Даних SQLite (tests/db/test_db.py)
from backend import database
#перевірка на роботу бази даних з замовленням №101
def test_initial_oreders_exist():
    database.init_db(reset=True)# 1. Arrange (Підготовка): перестворюємо чисту базу зі стартовими даними

    all_orders = database.get_all_orders()# 2. Act (Дія): дістаємо список усіх замовлень і окремо замовлення #101
    order_101 = database.get_order_by_id(101)

    # 3. Assert (Перевірка): звіряємо кількість і поля
    assert len(all_orders) == 3
    assert order_101 is not None
    assert order_101["name"] == "Олександр"
    assert order_101["total_price"] == 345