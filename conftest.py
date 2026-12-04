import os
import pytest
import allure
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from api.client import APIClient


@pytest.fixture
def api_client():
    client = APIClient()
    yield client
    client.session.close()


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--start-maximized")

    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False
    }
    options.add_experimental_option("prefs", prefs)

    # Headless mode for Docker
    if os.getenv("HEADLESS", "false").lower() == "true":
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")

    # Local or Remote WebDriver
    remote_url = os.getenv("REMOTE_URL")

    if remote_url:
        browser = webdriver.Remote(
            command_executor=remote_url,
            options=options
        )
    else:
        browser = webdriver.Chrome(options=options)

    yield browser

    browser.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")

        if driver:
            try:
                allure.attach(
                    driver.get_screenshot_as_png(),
                    name=f"Screenshot_{item.name}",
                    attachment_type=allure.attachment_type.PNG
                )
            except Exception:
                pass
