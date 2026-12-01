# Projekt – testy automatyczne The Internet

## Testowana aplikacja

[The Internet](https://the-internet.herokuapp.com) – publiczna aplikacja demonstracyjna do ćwiczeń
z automatyzacji testów. Testowane są 4 funkcjonalności:

1. **Logowanie** (`/login`) – formularz, przycisk, komunikaty błędów, wylogowanie.
2. **Lista rozwijana** (`/dropdown`).
3. **Okna JavaScript** (`/javascript_alerts`) – alert, confirm, prompt.
4. **Pola wyboru** (`/checkboxes`).

Narzędzia: Python, Selenium WebDriver, pytest, pytest-html, wzorzec Page Object Model.

## Struktura projektu

| Plik | Zawartość |
|---|---|
| `config.py` | adres aplikacji |
| `conftest.py` | fixture `driver` (setup/teardown), zrzut ekranu przy porażce |
| `pages.py` | obiekty stron (POM): `LoginPage`, `DropdownPage`, `AlertsPage`, `CheckboxesPage` |
| `data.py` | dane testowe (parametryzacja) |
| `test_login.py`, `test_dropdown.py`, `test_alerts.py`, `test_checkboxes.py` | testy |
| `pytest.ini` | konfiguracja pytest (raport HTML) |
| `requirements.txt` | biblioteki |

Lokalizatory: ID (`#username`, `#dropdown`, `#result`), CSS (`#login button`, `#checkboxes input`), XPath (przyciski alertów
po tekście). Synchronizacja: `WebDriverWait` (bez `time.sleep()`).

## Uruchomienie

```
pip install -r requirements.txt
pytest
```

Raport: `report.html`. Zrzuty ekranu nieudanych testów: katalog `screenshots/`.
Bez okna przeglądarki (PowerShell): `$env:HEADLESS="1"; pytest`

## Plan testów

Techniki: **EP** – podział na klasy równoważności, **AWB** – analiza wartości brzegowych
(hasło o 1 znak krótsze/dłuższe od poprawnego). Typ: P – pozytywny, N – negatywny.

| ID | Cel | Warunki wstępne | Kroki | Dane testowe | Oczekiwany rezultat | Typ / technika |
|---|---|---|---|---|---|---|
| TC01 | Logowanie poprawnymi danymi | otwarta strona `/login` | 1. Wpisz login i hasło 2. Kliknij Login | tomsmith / SuperSecretPassword! | „You logged into a secure area!”, adres `/secure` | P / EP |
| TC02 | Logowanie złym loginem | otwarta strona `/login` | jw. | tomek / SuperSecretPassword! | „Your username is invalid!”, adres `/login` | N / EP |
| TC03 | Logowanie złym hasłem | otwarta strona `/login` | jw. | tomsmith / wrongpassword | „Your password is invalid!”, adres `/login` | N / EP |
| TC04 | Logowanie z pustymi polami | otwarta strona `/login` | jw. | puste / puste | „Your username is invalid!”, adres `/login` | N / EP |
| TC05 | Hasło o 1 znak krótsze | otwarta strona `/login` | jw. | tomsmith / SuperSecretPassword | „Your password is invalid!” | N / AWB |
| TC06 | Hasło o 1 znak dłuższe | otwarta strona `/login` | jw. | tomsmith / SuperSecretPassword!! | „Your password is invalid!” | N / AWB |
| TC07 | Wylogowanie | otwarta strona `/login` | 1. Zaloguj się 2. Kliknij Logout | tomsmith / SuperSecretPassword! | „You logged out of the secure area!” | P |
| TC08 | Opcja domyślna listy | otwarta strona `/dropdown` | 1. Odczytaj wybraną opcję | – | „Please select an option” | P |
| TC09 | Wybór opcji 1 | otwarta strona `/dropdown` | 1. Wybierz opcję 2. Odczytaj wybraną | Option 1 | wybrana „Option 1” | P / EP |
| TC10 | Wybór opcji 2 | otwarta strona `/dropdown` | jw. | Option 2 | wybrana „Option 2” | P / EP |
| TC11 | Opcji domyślnej nie da się wybrać | otwarta strona `/dropdown` | 1. Sprawdź, czy opcja domyślna jest aktywna | – | opcja wyłączona (disabled) | N / EP |
| TC12 | Alert | otwarta strona `/javascript_alerts` | 1. Kliknij „Click for JS Alert” 2. Kliknij OK | – | tekst alertu „I am a JS Alert”, wynik „You successfully clicked an alert” | P |
| TC13 | Confirm – OK | otwarta strona `/javascript_alerts` | 1. Kliknij „Click for JS Confirm” 2. Kliknij OK | – | „You clicked: Ok” | P / EP |
| TC14 | Confirm – Cancel | otwarta strona `/javascript_alerts` | 1. Kliknij „Click for JS Confirm” 2. Kliknij Anuluj | – | „You clicked: Cancel” | N / EP |
| TC15 | Prompt z tekstem | otwarta strona `/javascript_alerts` | 1. Kliknij „Click for JS Prompt” 2. Wpisz tekst 3. Kliknij OK | Selenium | „You entered: Selenium” | P |
| TC16 | Login z wielką literą | otwarta strona `/login` | 1. Wpisz login i hasło 2. Kliknij Login | Tomsmith / SuperSecretPassword! | „Your username is invalid!”, adres `/login` | N / EP |
| TC17 | Puste hasło | otwarta strona `/login` | jw. | tomsmith / puste | „Your password is invalid!”, adres `/login` | N / EP |
| TC18 | Hasło małymi literami | otwarta strona `/login` | jw. | tomsmith / supersecretpassword! | „Your password is invalid!”, adres `/login` | N / EP |
| TC19 | Zawartość listy | otwarta strona `/dropdown` | 1. Odczytaj wszystkie opcje | – | „Please select an option”, „Option 1”, „Option 2” | P |
| TC20 | Prompt – Cancel | otwarta strona `/javascript_alerts` | 1. Kliknij „Click for JS Prompt” 2. Wpisz tekst 3. Kliknij Anuluj | Selenium | „You entered: null” | N / EP |
| TC21 | Prompt bez tekstu | otwarta strona `/javascript_alerts` | 1. Kliknij „Click for JS Prompt” 2. Kliknij OK | pusty tekst | „You entered:” | N / AWB |
| TC22 | Tekst okna confirm | otwarta strona `/javascript_alerts` | 1. Kliknij „Click for JS Confirm” 2. Odczytaj tekst | – | „I am a JS Confirm” | P |
| TC23 | Stan domyślny checkboxów | otwarta strona `/checkboxes` | 1. Odczytaj stan obu pól | – | 1. odznaczony, 2. zaznaczony | P |
| TC24 | Zaznaczenie checkboxa | otwarta strona `/checkboxes` | 1. Kliknij pierwsze pole | – | pierwsze pole zaznaczone | P |
| TC25 | Odznaczenie checkboxa | otwarta strona `/checkboxes` | 1. Kliknij drugie pole | – | drugie pole odznaczone | P |

## Macierz pokrycia

| Funkcjonalność | Przypadki testowe | Pozytywne | Negatywne |
|---|---|---|---|
| Logowanie | TC01–TC07, TC16–TC18 | TC01, TC07 | TC02–TC06, TC16–TC18 |
| Lista rozwijana | TC08–TC11, TC19 | TC08–TC10, TC19 | TC11 |
| Okna JavaScript | TC12–TC15, TC20–TC22 | TC12, TC13, TC15, TC22 | TC14, TC20, TC21 |
| Pola wyboru | TC23–TC25 | TC23–TC25 | – |

## Wyniki

| ID | Test | Wynik |
|---|---|---|
| TC01–TC06, TC16–TC18 | `test_login.py::test_login[...]` | |
| TC07 | `test_login.py::test_logout` | |
| TC08 | `test_dropdown.py::test_default_option` | |
| TC09–TC10 | `test_dropdown.py::test_choose_option[...]` | |
| TC11 | `test_dropdown.py::test_default_option_disabled` | |
| TC19 | `test_dropdown.py::test_all_options` | |
| TC12 | `test_alerts.py::test_alert` | |
| TC13–TC14 | `test_alerts.py::test_confirm[...]` | |
| TC15, TC20–TC21 | `test_alerts.py::test_prompt[...]` | |
| TC22 | `test_alerts.py::test_confirm_text` | |
| TC23 | `test_checkboxes.py::test_default_state` | |
| TC24–TC25 | `test_checkboxes.py::test_click_checkbox[...]` | |

Szczegóły: `report.html`.

## Defekty i problemy ze stabilnością

Defektów nie wykryto. Napotkane problemy i rozwiązania:

1. **Wolne ładowanie strony (serwer Heroku)** – element mógł nie istnieć zaraz po `driver.get()`.
   Rozwiązanie: każdy element jest pobierany przez `WebDriverWait` + `visibility_of_element_located`.
2. **Komunikat po wylogowaniu** – strona `/secure` też ma `#flash`, więc test mógł odczytać stary
   komunikat. Rozwiązanie: przed odczytem czekamy na adres `/login` (`EC.url_contains`).
3. **Alert pojawia się z opóźnieniem** – rozwiązanie: `EC.alert_is_present()`.
4. **Zrzut ekranu przy otwartym alercie** rzuca wyjątek – w `conftest.py` jest on przechwytywany,
   żeby nie zepsuć raportu.
5. **Niezależność testów** – każdy test dostaje nową przeglądarkę (fixture `driver`, zamykana po teście).
