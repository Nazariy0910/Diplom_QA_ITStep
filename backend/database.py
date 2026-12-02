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
INITIAL_MENU = [
    (1, "Класик Смеш Бургер", "burgers", 215, "270 г", 0, "🍔", "Хіт",
     "Соковита котлета з мармурової яловичини, подвійний сир Чеддер, мариновані огірки, карамелізована цибуля та фірмовий соус у булочці Бріош."),
    (2, "Діабло Халапеньйо Смеш", "burgers", 245, "295 г", 1, "🌶️", "Гострий",
     "Яловича смеш-котлета, сир Чеддер, багато перцю Халапеньйо, хрусткий бекон, томати та вогняний соус Шрірача-айолі."),
    (3, "Техас BBQ Бекон Бургер", "burgers", 265, "310 г", 0, "🥓", "Крафт",
     "Подвійна порція смаженого бекону, яловичина на грилі, кільця хрусткої цибулі фрі, Чеддер та димний соус BBQ."),
    (4, "Кріспі Чікен Трюфель", "burgers", 205, "260 г", 0, "🍗", "Ніжний",
     "Хрустке куряче філе у кукурудзяній паніровці, салат Айсберг, свіжі томати, пармезан і трюфельний соус."),
    (5, "Дабл Чіз Смеш Комбо", "combos", 345, "680 г", 0, "🍱", "Вигідно -15%",
     "Подвійний чізбургер (2 котлети), велика порція картоплі фрі з трюфельним соусом та банка крафтової коли 0.33 л."),
    (6, "Хот Вінгз & Бургер Комбо", "combos", 375, "720 г", 1, "🔥", "Гостре комбо",
     "Діабло Халапеньйо Бургер, 5 гострих курячих крилець у глазурі Баффало, картопляні діпи та напій."),
    (7, "Батат Фрі з пармезаном", "snacks", 125, "190 г", 0, "🍟", "Снек",
     "Хрусткий солодкий батат фрі, посипаний тертим витриманим пармезаном. Подається з трюфельним соусом."),
    (8, "Крафтовий Лимонад Манго-Чилі", "drinks", 85, "400 мл", 1, "🥤", "Власне виробництво",
     "Освіжаючий натуральний лимонад на основі пюре стиглого манго, соку лайма та легкої пікантної нотки чилі."),
]

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def reset_db():
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)
        print("Стару базу видалено.")
    init_db()

def init_db(reset: bool = True):
    with get_connection() as conn:
        cursor = conn.cursor()
        if reset:
            cursor.execute("DROP TABLE IF EXISTS orders")
            cursor.execute("DROP TABLE IF EXISTS menu_items")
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
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS menu_items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                category TEXT NOT NULL,
                price INTEGER NOT NULL,
                weight TEXT NOT NULL,
                spicy INTEGER NOT NULL DEFAULT 0,
                emoji TEXT DEFAULT '',
                badge TEXT DEFAULT '',
                description TEXT NOT NULL
            )
        """)

        cursor.execute("SELECT COUNT(*) as cnt FROM menu_items")
        if cursor.fetchone()["cnt"] == 0:
            cursor.executemany(
                """
                INSERT INTO menu_items (id, title, category, price, weight, spicy, emoji, badge, description)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                INITIAL_MENU
            )
        conn.commit()


def get_menu(category: str | None = None, spicy_only: bool = False) -> list[dict]:
    with get_connection() as conn:
        cursor = conn.cursor()
        query = "SELECT * FROM menu_items WHERE 1=1"
        params = []

        if category and category != "all":
            query += " AND category = ?"
            params.append(category)

        if spicy_only:
            query += " AND spicy = 1"

        query += " ORDER BY id"
        cursor.execute(query, params)

        items = []
        for row in cursor.fetchall():
            item = dict(row)
            item["spicy"] = bool(item["spicy"])  # перетворюємо 0/1 назад у False/True
            items.append(item)
        return items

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

def update_order_status(order_id: int, new_status: str) -> dict | None:
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            UPDATE orders SET status = ?
            WHERE id = ?
            """,
            (new_status, order_id),
        )
        conn.commit()
        if cursor.rowcount == 0:
            return None
        return get_order_by_id(order_id)

def delete_order(order_id: int) -> bool:
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM orders WHERE id = ?", (order_id,))
        conn.commit()
        return cursor.rowcount > 0

def update_order_status(order_id: int, new_status: str) -> bool:
    """SQL UPDATE: Змінює статус існуючого замовлення."""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE orders SET status = ? WHERE id = ?",
            (new_status, order_id),
        )
        conn.commit()
        return cursor.rowcount > 0


def get_orders_by_phone(phone: str) -> list[dict]:
    """SQL SELECT: Знаходить усі замовлення клієнта за номером телефону."""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM orders WHERE phone = ?", (phone,))
        return [dict(row) for row in cursor.fetchall()]

if __name__ == "__main__":
    init_db()
    print("Усі замовлення в базі:", get_all_orders())