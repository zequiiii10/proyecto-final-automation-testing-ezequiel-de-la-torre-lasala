import base64
import logging
import os
import re
from datetime import datetime
from pathlib import Path

import pytest
import pytest_html
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.api_client import ApiClient
from utils.data_loader import load_data

ROOT = Path(__file__).resolve().parent


def pytest_addoption(parser):
    parser.addoption("--headless", action="store_true", help="Ejecutar Chrome sin interfaz")


@pytest.fixture
def driver(request):
    options = Options()
    if request.config.getoption("--headless"):
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1440,1000")
    options.add_argument("--disable-dev-shm-usage")
    browser = webdriver.Chrome(options=options)
    logging.info("Chrome iniciado")
    try:
        yield browser
    finally:
        browser.quit()
        logging.info("Chrome cerrado")


@pytest.fixture
def login_page(driver):
    page = LoginPage(driver)
    page.open(os.getenv("UI_BASE_URL", "https://www.saucedemo.com/"))
    return page


@pytest.fixture
def inventory(driver, login_page):
    login_page.login(**load_data("login_data.json")["valid"][0])
    page = InventoryPage(driver)
    assert page.is_loaded()
    return page


@pytest.fixture
def api():
    client = ApiClient(os.getenv("API_BASE_URL", "https://jsonplaceholder.typicode.com"))
    try:
        yield client
    finally:
        client.close()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Adjunta evidencias sin ocultar el error original de la prueba."""
    outcome = yield
    report = outcome.get_result()
    if report.failed and report.when in ("setup", "call"):
        browser = item.funcargs.get("driver")
        if browser is not None:
            try:
                folder = ROOT / "reports" / "screenshots"
                folder.mkdir(parents=True, exist_ok=True)
                name = re.sub(r"[^a-zA-Z0-9_-]", "_", item.nodeid)
                stamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
                path = folder / f"{name[:140]}_{stamp}.png"
                png = browser.get_screenshot_as_png()
                path.write_bytes(png)
                extras = getattr(report, "extras", [])
                extras.append(pytest_html.extras.png(base64.b64encode(png).decode("ascii"), name="Captura del fallo"))
                report.extras = extras
                logging.info("Captura guardada: %s", path)
            except Exception:
                logging.exception("No fue posible capturar evidencia")
