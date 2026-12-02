# УРОК 6: UI-автотести на Selenium WebDriver (tests/ui/test_ui.py)
# Тут ми напишемо UI та End-to-End автотести з використанням Page Object Model та Allure.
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