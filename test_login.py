"""Testy logowania (/login)."""
import pytest

from data import LOGIN_CASES, PASSWORD, USERNAME
from pages import LoginPage


@pytest.mark.parametrize("username, password, message, path", LOGIN_CASES)
def test_login(driver, username, password, message, path):
    """TC01–TC06, TC16–TC18: logowanie poprawnymi i błędnymi danymi."""
    page = LoginPage(driver)
    page.open()
    assert message in page.login(username, password)
    assert driver.current_url.endswith(path)


def test_logout(driver):
    """TC07: wylogowanie po poprawnym zalogowaniu."""
    page = LoginPage(driver)
    page.open()
    page.login(USERNAME, PASSWORD)
    assert "You logged out of the secure area!" in page.logout()
