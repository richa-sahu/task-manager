import pytest
from playwright.sync_api import sync_playwright

from pages.login_page import LoginPage
from pages.tasks_page import TasksPage


@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        yield b
        b.close()


@pytest.fixture(scope="session")
def context(browser):
    ctx = browser.new_context(viewport={"width": 1400, "height": 900})
    yield ctx
    ctx.close()


@pytest.fixture(scope="function")
def page(context):
    p = context.new_page()
    yield p
    p.close()


@pytest.fixture(scope="function")
def login_page(page):
    lp = LoginPage(page)
    lp.open_login_page()
    return lp


@pytest.fixture(scope="function")
def tasks_page(page):
    login = LoginPage(page)
    login.open_login_page()
    login.login("admin", "password123")
    login.login_should_succeed()
    tp = TasksPage(page)
    tp.reload()
    return tp


@pytest.fixture(scope="function", autouse=True)
def logout_after_test(page):
    yield
    if "tasks.html" in page.url:
        tasks = TasksPage(page)
        tasks.click_logout()
