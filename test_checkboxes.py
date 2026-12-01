"""Testy pól wyboru (/checkboxes)."""
import pytest

from data import CHECKBOX_CASES, CHECKBOX_DEFAULT
from pages import CheckboxesPage


def test_default_state(driver):
    """TC23: domyślnie pierwszy checkbox odznaczony, drugi zaznaczony."""
    page = CheckboxesPage(driver)
    page.open()
    assert page.states() == CHECKBOX_DEFAULT


@pytest.mark.parametrize("index, expected", CHECKBOX_CASES)
def test_click_checkbox(driver, index, expected):
    """TC24–TC25: kliknięcie zmienia stan checkboxa."""
    page = CheckboxesPage(driver)
    page.open()
    page.click(index)
    assert page.states()[index] == expected
