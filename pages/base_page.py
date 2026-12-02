# УРОК 5.1: Базовий клас Page Object (base_page.py)
# Тут ми напишемо клас BasePage з очікуваннями WebDriverWait.
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    """Базовий клас Page Object Model із явною синхронізацією WebDriverWait."""

    def __init__(self, driver: WebDriver, base_url: str):
        self.driver = driver
        self.base_url = base_url
        self.wait = WebDriverWait(driver, 10)  # Чекаємо до 10 секунд, якщо елемент ще не з'явився

    def open(self, path: str = "/"):
        self.driver.get(f"{self.base_url}{path}")

    def find_visible(self, locator: tuple):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator: tuple):
        el = self.wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});", el)
        el.click()

    def type_text(self, locator: tuple, text: str):
        el = self.find_visible(locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});", el)
        el.clear()
        el.send_keys(text)

    def get_text(self, locator: tuple) -> str:
        return self.find_visible(locator).text.strip()