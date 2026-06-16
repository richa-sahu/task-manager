import pytest
from pages.login_page import LoginPage
from pages.tasks_page import TasksPage

@pytest.mark.smoke
def test_login_page_loads(login_page):
    assert login_page.get_title() == "Login — Task Manager"
    assert login_page.is_visible(login_page.USERNAME)
    assert login_page.is_visible(login_page.PASSWORD)
    assert login_page.is_visible(login_page.LOGIN_BTN)

@pytest.mark.smoke
def test_valid_login_admin(login_page):
    login_page.login("admin", "password123")
    login_page.login_should_succeed()

@pytest.mark.smoke
def test_welcome_message_shows_username(login_page):
    login_page.login("admin", "password123")
    login_page.login_should_succeed()
    tasks = TasksPage(login_page.page)
    assert tasks.get_welcome_username() == "admin"


def test_second_user_can_login(login_page):
    login_page.login("user", "test1234")
    login_page.login_should_succeed()
    tasks = TasksPage(login_page.page)
    assert tasks.get_welcome_username() == "user"


def test_wrong_password_shows_error(login_page):
    login_page.login("admin", "wrongpassword")
    assert login_page.is_error_visible()
    assert login_page.get_error_message() == "Invalid username or password. Please try again."


def test_wrong_username_shows_error(login_page):
    login_page.login("unknown", "password123")
    assert login_page.is_error_visible()
    assert login_page.get_error_message() == "Invalid username or password. Please try again."


def test_empty_username_shows_error(login_page):
    login_page.enter_password("password123")
    login_page.click_sign_in()
    assert login_page.is_error_visible()
    assert login_page.get_error_message() == "Please enter your username."


def test_empty_password_shows_error(login_page):
    login_page.enter_username("admin")
    login_page.click_sign_in()
    assert login_page.is_error_visible()
    assert login_page.get_error_message() == "Please enter your password."


def test_both_fields_empty_shows_error(login_page):
    login_page.click_sign_in()
    assert login_page.is_error_visible()
    assert login_page.get_error_message() == "Please enter your username and password."


def test_logout_returns_to_login(login_page):
    login_page.login("admin", "password123")
    login_page.login_should_succeed()
    tasks = TasksPage(login_page.page)
    tasks.click_logout()
    assert login_page.get_title() == "Login — Task Manager"
