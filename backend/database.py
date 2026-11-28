import os
import sqlite3

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "smashgrill.db")

# Готові тестові замовлення (101, 102, 103), які автоматично додаються в базу
INITIAL_ORDERS = [
    (
        101,
        "Олександр",
        "+380501112233",
        "вул. Хрещатик, 24",
        "Дабл Чіз Смеш Комбо x1",
        345,
        "BURGER20",
        "Готується на грилі 🔥",
    ),
    (
        102,
        "Марія",
        "+380672223344",
        "вул. Січових Стрільців, 15, кв. 42",
        "Техас BBQ Бекон Бургер x2",
        530,
        "",
        "Кур’єр вже в дорозі 🛵",
    ),
    (
        103,
        "Ігор",
        "+380933334455",
        "Самовивіз",
        "Класик Смеш Бургер x1, Батат Фрі з пармезаном x1",
        340,
        "FREEDEL",
        "Доставлено ✅",
    ),
]


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)
        print("Стару базу видалено.")

def init_db():
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                phone TEXT NOT NULL,
                address TEXT NOT NULL,
                items TEXT NOT NULL,
                total_price INTEGER NOT NULL,
                promo_code TEXT DEFAULT '',
                status TEXT DEFAULT 'Готується на грилі 🔥'
            )
        """)

        # Якщо таблиця порожня — заповнюємо її стартовими замовленнями 101, 102, 103
        cursor.execute("SELECT COUNT(*) as cnt FROM orders")
        if cursor.fetchone()["cnt"] == 0:
            cursor.executemany(
                """
                INSERT INTO orders (id, name, phone, address, items, total_price, promo_code, status)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                INITIAL_ORDERS,
            )
        conn.commit()


def create_order(name: str, phone: str, address: str, items: str, total_price: int, promo_code: str = "") -> dict:
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO orders (name, phone, address, items, total_price, promo_code)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (name, phone, address, items, total_price, promo_code),
        )
        new_id = cursor.lastrowid
        conn.commit()
        return get_order_by_id(new_id)


def get_order_by_id(order_id: int) -> dict | None:
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM orders WHERE id = ?", (order_id,))
        row = cursor.fetchone()
        return dict(row) if row else None


def get_all_orders() -> list[dict]:
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM orders ORDER BY id DESC")
        return [dict(row) for row in cursor.fetchall()]


def delete_order(order_id: int) -> bool:
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM orders WHERE id = ?", (order_id,))
        conn.commit()
        return cursor.rowcount > 0


if __name__ == "__main__":
    init_db()
    print("Усі замовлення в базі:", get_all_orders())