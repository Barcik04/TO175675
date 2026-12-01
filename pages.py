"""Page Object Model – jedna klasa na każdą testowaną stronę."""
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait

from config import BASE_URL


class BasePage:
    """Wspólny kod stron: driver, otwieranie strony, oczekiwanie."""

    PATH = ""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        """Otwiera stronę BASE_URL + PATH."""
        self.driver.get(BASE_URL + self.PATH)

    def find(self, locator):
        """Czeka, aż element będzie widoczny i go zwraca."""
        return self.wait.until(EC.visibility_of_element_located(locator))


class LoginPage(BasePage):
    """Strona /login – formularz logowania."""

    PATH = "/login"
    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "#login button")
    LOGOUT_BUTTON = (By.CSS_SELECTOR, "a[href='/logout']")
    FLASH = (By.ID, "flash")

    def login(self, username, password):
        """Wypełnia formularz i zwraca tekst komunikatu."""
        self.find(self.USERNAME).send_keys(username)
        self.find(self.PASSWORD).send_keys(password)
        self.find(self.LOGIN_BUTTON).click()
        return self.find(self.FLASH).text

    def logout(self):
        """Klika Logout i zwraca tekst komunikatu."""
        self.find(self.LOGOUT_BUTTON).click()
        self.wait.until(EC.url_contains("/login"))
        return self.find(self.FLASH).text


class DropdownPage(BasePage):
    """Strona /dropdown – lista rozwijana."""

    PATH = "/dropdown"
    DROPDOWN = (By.ID, "dropdown")

    def select(self):
        """Zwraca obiekt Select dla listy."""
        return Select(self.find(self.DROPDOWN))

    def choose(self, text):
        """Wybiera opcję po widocznym tekście."""
        self.select().select_by_visible_text(text)

    def selected_text(self):
        """Tekst aktualnie wybranej opcji."""
        return self.select().first_selected_option.text


class AlertsPage(BasePage):
    """Strona /javascript_alerts – alert, confirm, prompt."""

    PATH = "/javascript_alerts"
    RESULT = (By.ID, "result")

    def click_button(self, text):
        """Klika przycisk o podanym tekście i zwraca otwarty alert."""
        self.find((By.XPATH, f"//button[text()='{text}']")).click()
        return self.wait.until(EC.alert_is_present())

    def result_text(self):
        """Tekst wyniku pod przyciskami."""
        return self.find(self.RESULT).text


class CheckboxesPage(BasePage):
    """Strona /checkboxes – pola wyboru."""

    PATH = "/checkboxes"
    CHECKBOXES = (By.CSS_SELECTOR, "#checkboxes input[type='checkbox']")

    def checkboxes(self):
        """Lista wszystkich checkboxów na stronie."""
        return self.wait.until(
            EC.visibility_of_all_elements_located(self.CHECKBOXES))

    def states(self):
        """Lista stanów checkboxów (True = zaznaczony)."""
        return [box.is_selected() for box in self.checkboxes()]

    def click(self, index):
        """Klika checkbox o podanym numerze (od 0)."""
        self.checkboxes()[index].click()
