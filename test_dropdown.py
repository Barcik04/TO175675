"""Testy listy rozwijanej (/dropdown)."""
import pytest

from data import DROPDOWN_CASES, DROPDOWN_DEFAULT, DROPDOWN_OPTIONS
from pages import DropdownPage


def test_default_option(driver):
    """TC08: domyślnie wybrana jest opcja 'Please select an option'."""
    page = DropdownPage(driver)
    page.open()
    assert page.selected_text() == DROPDOWN_DEFAULT


@pytest.mark.parametrize("option", DROPDOWN_CASES)
def test_choose_option(driver, option):
    """TC09–TC10: wybór opcji z listy."""
    page = DropdownPage(driver)
    page.open()
    page.choose(option)
    assert page.selected_text() == option


def test_default_option_disabled(driver):
    """TC11: opcji domyślnej nie da się wybrać (jest wyłączona)."""
    page = DropdownPage(driver)
    page.open()
    assert not page.select().options[0].is_enabled()


def test_all_options(driver):
    """TC19: lista zawiera dokładnie 3 opcje."""
    page = DropdownPage(driver)
    page.open()
    texts = [option.text for option in page.select().options]
    assert texts == DROPDOWN_OPTIONS
