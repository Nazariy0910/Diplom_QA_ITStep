# УРОК 5.2: Page Object головної сторінки «БудМайстер» (main_page.py)
# Тут ми зберемо локатори елементів сайту та методи для взаємодії з ними.
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class MainPage(BasePage):
    """Page Object головної сторінки бургерної «Smash & Grill»."""

    # --- Локатори (адреси елементів на сайті) ---
    HERO_TITLE = (By.TAG_NAME, "h1")
    MENU_CARDS = (By.CSS_SELECTOR, "#menuGrid .menu-card")

    # --- Дії користувача ---
    def get_hero_title(self) -> str:
        return self.get_text(self.HERO_TITLE)

    def filter_menu_by_category(self, category: str) -> None:
        # Шукаємо кнопку фільтра за атрибутом data-filter (наприклад, 'burgers', 'combos', 'all')
        filter_btn = (By.CSS_SELECTOR, f".filter-btn[data-filter='{category}']")
        self.click(filter_btn)

    def get_menu_cards_count(self) -> int:
        # Переконуємося, що хоча б одна картка видима, і рахуємо їхню кількість
        self.find_visible(self.MENU_CARDS)
        return len(self.driver.find_elements(*self.MENU_CARDS))