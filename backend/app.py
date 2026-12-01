# УРОК 2: Сервер та REST API на FastAPI (app.py)
# Тут ми створимо ендпоінти API та підключимо наш фронтенд із папки site/.
import os
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from backend import database
from pydantic import BaseModel

# Створюємо головний об'єкт вебсервера

app = FastAPI(title="Smash & Grill API", version="1.0.0")

# Гарантуємо, що при запуску сервера база даних і таблиці вже створені
database.init_db()

class OrderCreate(BaseModel):
    name: str
    phone: str
    address: str
    items: str
    total_price: int
    promo_code: str = ""

class OrderStatusUpdate(BaseModel):
    status: str

# Перший маршрут (endpoint) для перевірки, що сервер працює
@app.get("/api/health")
def health_check():
    return {"status": "ok", "service": "Smash & Grill"}

@app.get('/api/menu')
def get_menu(category: str | None = None, spicy_only: bool = False):
    return database.get_menu(category=category, spicy_only=spicy_only)

@app.post("/api/orders", status_code=201)
def create_order(order: OrderCreate):
    return database.create_order(
        name=order.name,
        phone=order.phone,
        address=order.address,
        items=order.items,
        total_price=order.total_price,
        promo_code=order.promo_code,
    )
@app.get("/api/orders")
def get_orders():
    return database.get_all_orders()

@app.get("/api/orders/{order_id}")
def get_order(order_id: int):
    order = database.get_order_by_id(order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Замовлення не знайдено")
    return order
@app.patch("/api/orders/{order_id}")
def update_order_status(order_id: int, body: OrderStatusUpdate):
    updated = database.update_order_status(order_id, body.status)
    if not updated:
        raise HTTPException(status_code=404, detail="Замовлення не знайдено")
    return updated


@app.delete("/api/orders/{order_id}")
def delete_order(order_id: int):
    deleted = database.delete_order(order_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Замовлення не знайдено")
    return {"deleted": True, "order_id": order_id}

SITE_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "site")
app.mount("/", StaticFiles(directory=SITE_DIR, html=True), name="site")