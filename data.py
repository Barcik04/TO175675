"""Dane testowe (oddzielone od logiki testów)."""
import pytest

# publiczne dane demo podane na stronie /login
USERNAME = "tomsmith"
PASSWORD = "SuperSecretPassword!"

# (login, hasło, oczekiwany komunikat, oczekiwany adres)
LOGIN_CASES = [
    pytest.param(USERNAME, PASSWORD,
                 "You logged into a secure area!", "/secure",
                 id="TC01-poprawne-dane"),
    pytest.param("tomek", PASSWORD,
                 "Your username is invalid!", "/login",
                 id="TC02-zly-login"),
    pytest.param(USERNAME, "wrongpassword",
                 "Your password is invalid!", "/login",
                 id="TC03-zle-haslo"),
    pytest.param("", "",
                 "Your username is invalid!", "/login",
                 id="TC04-puste-pola"),
    pytest.param(USERNAME, PASSWORD[:-1],
                 "Your password is invalid!", "/login",
                 id="TC05-haslo-o-1-znak-krotsze"),
    pytest.param(USERNAME, PASSWORD + "!",
                 "Your password is invalid!", "/login",
                 id="TC06-haslo-o-1-znak-dluzsze"),
    pytest.param("Tomsmith", PASSWORD,
                 "Your username is invalid!", "/login",
                 id="TC16-login-wielka-litera"),
    pytest.param(USERNAME, "",
                 "Your password is invalid!", "/login",
                 id="TC17-puste-haslo"),
    pytest.param(USERNAME, PASSWORD.lower(),
                 "Your password is invalid!", "/login",
                 id="TC18-haslo-male-litery"),
]

DROPDOWN_DEFAULT = "Please select an option"
DROPDOWN_OPTIONS = ["Please select an option", "Option 1", "Option 2"]
DROPDOWN_CASES = [
    pytest.param("Option 1", id="TC09-opcja-1"),
    pytest.param("Option 2", id="TC10-opcja-2"),
]

# (akceptuj?, oczekiwany wynik)
CONFIRM_CASES = [
    pytest.param(True, "You clicked: Ok", id="TC13-confirm-ok"),
    pytest.param(False, "You clicked: Cancel", id="TC14-confirm-cancel"),
]

# (wpisany tekst, akceptuj?, oczekiwany wynik)
PROMPT_CASES = [
    pytest.param("Selenium", True, "You entered: Selenium",
                 id="TC15-prompt-tekst"),
    pytest.param("Selenium", False, "You entered: null",
                 id="TC20-prompt-cancel"),
    pytest.param("", True, "You entered:", id="TC21-prompt-pusty"),
]

CHECKBOX_DEFAULT = [False, True]
# (numer checkboxa, oczekiwany stan po kliknięciu)
CHECKBOX_CASES = [
    pytest.param(0, True, id="TC24-zaznacz-pierwszy"),
    pytest.param(1, False, id="TC25-odznacz-drugi"),
]
