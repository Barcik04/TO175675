"""Fixture z przeglądarką i zrzut ekranu, gdy test się nie powiedzie."""
import os
import re
from pathlib import Path

import pytest
from selenium import webdriver

SCREENSHOT_DIR = Path(__file__).parent / "screenshots"


@pytest.fixture
def driver():
    """Nowa przeglądarka Chrome dla każdego testu."""
    options = webdriver.ChromeOptions()
    if os.getenv("HEADLESS") == "1":        # bez okna przeglądarki
        options.add_argument("--headless=new")
        options.add_argument("--window-size=1280,900")
    drv = webdriver.Chrome(options=options)
    drv.implicitly_wait(0)          # tylko oczekiwanie jawne
    yield drv
    drv.quit()


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    """Po nieudanym teście zapisuje zrzut ekranu do screenshots/."""
    report = yield
    if report.when == "call" and report.failed:
        drv = item.funcargs.get("driver")
        if drv is not None:
            SCREENSHOT_DIR.mkdir(exist_ok=True)
            name = re.sub(r"[^\w.-]", "_", item.name) + ".png"
            try:
                drv.save_screenshot(str(SCREENSHOT_DIR / name))
            except Exception:   # np. otwarty alert
                pass
    return report
