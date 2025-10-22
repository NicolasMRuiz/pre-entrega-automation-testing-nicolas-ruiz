import os
import time
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options

REPORTS_DIR = os.path.join(os.getcwd(), "reports")
SCREENSHOT_DIR = os.path.join(REPORTS_DIR, "screenshots")
os.makedirs(SCREENSHOT_DIR, exist_ok=True)

@pytest.fixture(scope="session")
def base_url():
    return "https://www.saucedemo.com/"

@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--window-size=1366,768")
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        driver = item.funcargs.get("driver")
        if driver:
            ts = int(time.time() * 1000)
            name = f"{item.name}_{ts}.png"
            path = os.path.join(SCREENSHOT_DIR, name)
            try:
                driver.save_screenshot(path)
                if hasattr(rep, 'extra'):
                    from pytest_html import extras
                    rep.extra.append(extras.image(path))
            except Exception:
                pass
