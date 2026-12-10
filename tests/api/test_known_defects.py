"""Тести на відомі дефекти (known defects).

Кожен тест описує ПРАВИЛЬНУ поведінку системи і зараз очікувано падає
(xfail, strict=True), бо дефект ще не виправлено:

* BUG-04: POST /api/orders приймає від'ємну/нульову суму та порожні рядки (TC-20).

Коли дефект виправлять, тест дасть XPASS, а через strict=True це стане
помилкою: сигнал прибрати маркер xfail і закрити баг-репорт.

Адреса API береться зі змінної середовища API_BASE_URL або фікстури base_url.
"""
import os

import pytest
import requests

VALID_ORDER = {
    "name": "QA Defect Check",
    "phone": "+380501234567",
    "address": "вул. Хрещатик, 1",
    "items": "Тестове замовлення",
    "total_price": 265,
}

INVALID_PAYLOADS = {
    "negative_price_and_empty_fields": {
        "name": "", "phone": "123", "address": "", "items": "", "total_price": -500,
    },
    "negative_price_valid_fields": {**VALID_ORDER, "total_price": -500},
    "zero_price": {**VALID_ORDER, "total_price": 0},
    "empty_strings_valid_price": {**VALID_ORDER, "name": "", "address": "", "items": ""},
}


def _cleanup(orders_url: str, response: requests.Response) -> None:
    """Видаляє запис, який сервер помилково створив, щоб не засмічувати БД."""
    try:
        body = response.json()
    except ValueError:
        return
    order_id = body.get("id") or body.get("order_id")
    if order_id is not None:
        requests.delete(f"{orders_url}/{order_id}", timeout=10)


@pytest.mark.xfail(
    reason="BUG-04: POST /api/orders приймає невалідні дані (201 замість 422)",
    strict=True,
)
@pytest.mark.parametrize(
    "payload", list(INVALID_PAYLOADS.values()), ids=list(INVALID_PAYLOADS.keys())
)
def test_bug04_invalid_order_is_rejected_with_422(base_url, payload):
    target_url = os.getenv("API_BASE_URL", base_url)
    orders_url = f"{target_url}/api/orders"

    response = requests.post(orders_url, json=payload, timeout=10)
    if response.status_code in (200, 201):
        _cleanup(orders_url, response)
    assert response.status_code == 422, (
        f"Очікувалось 422, отримано {response.status_code} для {payload}"
    )
