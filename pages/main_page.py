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

    # --- Локатори Кошика та Промокодів ---
    BTN_HERO_COMBO = (By.ID, "addHeroCombo")
    PROMO_INPUT = (By.ID, "promoInput")
    BTN_APPLY_PROMO = (By.ID, "applyPromoBtn")
    PROMO_MSG = (By.ID, "promoMsg")
    DELIVERY_PRICE = (By.ID, "deliveryPrice")
    DISCOUNT_PRICE = (By.ID, "discountPrice")
    FINAL_TOTAL_PRICE = (By.ID, "finalTotalPrice")

        # --- Локатори Оформлення замовлення та Трекінгу ---
    INPUT_NAME = (By.ID, "name")
    INPUT_PHONE = (By.ID, "phone")
    INPUT_ADDRESS = (By.ID, "address")
    BTN_SUBMIT_ORDER = (By.ID, "submitOrderBtn")
    ORDER_OK = (By.ID, "orderOk")
    BTN_OPEN_CHECKOUT = (By.ID, "openCheckoutBtn")

    TRACK_INPUT = (By.ID, "trackInput")
    BTN_TRACK = (By.ID, "trackBtn")
    TRACK_STATUS = (By.ID, "trackStatusBadge")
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

    def add_hero_combo_to_cart(self) -> None:
        self.click(self.BTN_HERO_COMBO)

    def apply_promo_code(self, code: str) -> str:
        self.type_text(self.PROMO_INPUT, code)
        self.click(self.BTN_APPLY_PROMO)
        return self.get_text(self.PROMO_MSG)

    def get_delivery_price(self) -> str:
        return self.get_text(self.DELIVERY_PRICE)

    def get_discount_price(self) -> str:
        return self.get_text(self.DISCOUNT_PRICE)

    def get_final_total_price(self) -> str:
        return self.get_text(self.FINAL_TOTAL_PRICE)
    
    def place_order(self, name: str, phone: str, address: str) -> str:
        self.click(self.BTN_OPEN_CHECKOUT)
        self.type_text(self.INPUT_NAME, name)
        self.type_text(self.INPUT_PHONE, phone)
        self.type_text(self.INPUT_ADDRESS, address)
        self.click(self.BTN_SUBMIT_ORDER)
        return self.get_text(self.ORDER_OK)

    def track_order(self, order_id: int) -> str:
        self.type_text(self.TRACK_INPUT, str(order_id))
        self.click(self.BTN_TRACK)
        return self.get_text(self.TRACK_STATUS)