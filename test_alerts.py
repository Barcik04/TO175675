"""Testy okien JavaScript (/javascript_alerts)."""
import pytest

from data import CONFIRM_CASES, PROMPT_CASES
from pages import AlertsPage


def test_alert(driver):
    """TC12: alert – akceptacja."""
    page = AlertsPage(driver)
    page.open()
    alert = page.click_button("Click for JS Alert")
    assert alert.text == "I am a JS Alert"
    alert.accept()
    assert page.result_text() == "You successfully clicked an alert"


@pytest.mark.parametrize("accept, expected", CONFIRM_CASES)
def test_confirm(driver, accept, expected):
    """TC13–TC14: confirm – OK albo Cancel."""
    page = AlertsPage(driver)
    page.open()
    alert = page.click_button("Click for JS Confirm")
    if accept:
        alert.accept()
    else:
        alert.dismiss()
    assert page.result_text() == expected


def test_confirm_text(driver):
    """TC22: confirm pokazuje poprawny tekst."""
    page = AlertsPage(driver)
    page.open()
    alert = page.click_button("Click for JS Confirm")
    assert alert.text == "I am a JS Confirm"
    alert.accept()


@pytest.mark.parametrize("text, accept, expected", PROMPT_CASES)
def test_prompt(driver, text, accept, expected):
    """TC15, TC20–TC21: prompt – wpisanie tekstu, OK albo Cancel."""
    page = AlertsPage(driver)
    page.open()
    alert = page.click_button("Click for JS Prompt")
    alert.send_keys(text)
    if accept:
        alert.accept()
    else:
        alert.dismiss()
    assert page.result_text() == expected
