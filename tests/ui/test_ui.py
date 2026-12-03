# УРОК 6: UI-автотести на Selenium WebDriver (tests/ui/test_ui.py)
# Тут ми напишемо UI та End-to-End автотести з використанням Page Object Model та Allure.
import pytest
from pages.main_page import MainPage

def test_menu_filtering_burgers(driver, base_url):
    # 1. Arrange: відкриваємо головну сторінку у Chrome
    page = MainPage(driver, base_url)
    page.open()

    # Перевіряємо, що сайт відкрився і показує всі 8 страв
    assert "смеш-бургери" in page.get_hero_title().lower()
    assert page.get_menu_cards_count() == 8

    # 2. Act: натискаємо фільтр «Бургери»
    page.filter_menu_by_category("burgers")

    # 3. Assert: на екрані має залишитися рівно 4 бургери
    assert page.get_menu_cards_count() == 4

@pytest.mark.parametrize(
    "category, expected_count",
    [
        ("all", 8),
        ("burgers", 4),
        ("combos", 2),
        ("snacks", 1),
        ("drinks", 1),
    ],
)


def test_menu_filtering_by_category(driver, base_url, category, expected_count):
    # 1. Arrange: відкриваємо сторінку
    page = MainPage(driver, base_url)
    page.open()

    # 2. Act: натискаємо потрібний фільтр
    page.filter_menu_by_category(category)

    # 3. Assert: перевіряємо очікувану кількість страв
    assert page.get_menu_cards_count() == expected_count

def test_custom_burger_builder_and_add_to_cart(driver, base_url):
    # 1. Arrange: відкриваємо сторінку
    page = MainPage(driver, base_url)
    page.open()

    # 2. Act: обираємо подвійну котлету (275 грн), додаємо сир (+35) та бекон (+45)
    page.select_patty("275")
    page.add_cheese_and_bacon()

    # 3. Assert: перевіряємо перерахунок ціни та ваги
    assert page.get_custom_burger_price() == "355 ₴"
    assert page.get_custom_burger_weight() == "485 г"

    # 4. Act & Assert: додаємо авторський бургер у кошик і перевіряємо лічильник у шапці
    page.add_custom_burger_to_cart()
    assert page.get_cart_count() == "1"

def test_builder_change_patty_updates_price(driver, base_url):
    page = MainPage(driver, base_url)
    page.open()

    # За замовчуванням ціна 185 ₴, обираємо подвійну котлету за "275"
    page.select_patty("275")

    assert page.get_custom_burger_price() == "275 ₴"

def test_promo_code_burger20_and_delivery_free(driver, base_url):
    page = MainPage(driver, base_url)
    page.open()
        # Крок 1: Додаємо 1 комбо (345 ₴ < 600 ₴ -> доставка 80 ₴, разом 425 ₴)        
    page.add_hero_combo_to_cart()
    assert page.get_delivery_price() == "80 ₴"
    assert page.get_final_total_price() == "425 ₴"
    
            # Крок 2: Вводимо промокод BURGER20 (-20% = 69 ₴ -> разом 356 ₴)
    promo_text = page.apply_promo_code("BURGER20")
    assert "BURGER20" in promo_text
    assert "69 ₴" in page.get_discount_price()
    assert page.get_final_total_price() == "356 ₴"
    
    