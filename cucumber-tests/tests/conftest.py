import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

from pages.login_page import LoginPage
from pages.tasks_page import TasksPage


@pytest.fixture(scope="session")
def driver():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-extensions")
    options.add_argument("--remote-debugging-port=9222")
    service = Service(ChromeDriverManager().install())
    d = webdriver.Chrome(service=service, options=options)
    d.set_window_size(1400, 900)
    yield d
    d.quit()


@pytest.fixture(scope="function")
def login_page(driver):
    page = LoginPage(driver)
    page.open_login_page()
    return page


@pytest.fixture(scope="function")
def tasks_page(driver):
    login = LoginPage(driver)
    login.open_login_page()
    login.login("admin", "password123")
    login.login_should_succeed()
    page = TasksPage(driver)
    page.driver.refresh()
    return page


@pytest.fixture(scope="function", autouse=True)
def logout_after_test(driver):
    yield
    current_url = driver.current_url
    if "tasks.html" in current_url:
        tasks = TasksPage(driver)
        tasks.click_logout()