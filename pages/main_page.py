# УРОК 5.2: Page Object головної сторінки «БудМайстер» (main_page.py)
# Тут ми зберемо локатори елементів сайту та методи для взаємодії з ними.
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support.ui import Select

class MainPage(BasePage):
    """Page Object головної сторінки бургерної «Smash & Grill»."""

    # --- Локатори (адреси елементів на сайті) ---
    HERO_TITLE = (By.TAG_NAME, "h1")
    MENU_CARDS = (By.CSS_SELECTOR, "#menuGrid .menu-card")
        # --- Локатори Конструктора бургера ---
    PATTY_SELECT = (By.ID, "pattySelect")
    TOP_CHEESE = (By.ID, "topCheese")
    TOP_BACON = (By.ID, "topBacon")
    CUSTOM_PRICE = (By.ID, "customPrice")
    CUSTOM_WEIGHT = (By.ID, "customWeight")
    BTN_ADD_CUSTOM = (By.ID, "addCustomBurger")
    CART_COUNT = (By.ID, "cartCount")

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

    def select_patty(self, value: str) -> None:
        select_el = self.find_visible(self.PATTY_SELECT)
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});",
            select_el,
        )
        Select(select_el).select_by_value(value)

    def add_cheese_and_bacon(self) -> None:
        self.click(self.TOP_CHEESE)
        self.click(self.TOP_BACON)

    def get_custom_burger_price(self) -> str:
        return self.get_text(self.CUSTOM_PRICE)

    def get_custom_burger_weight(self) -> str:
        return self.get_text(self.CUSTOM_WEIGHT)

    def add_custom_burger_to_cart(self) -> None:
        self.click(self.BTN_ADD_CUSTOM)

    def get_cart_count(self) -> str:
        return self.get_text(self.CART_COUNT)