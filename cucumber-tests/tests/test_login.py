import pytest
from pytest_bdd import given, when, then, parsers, scenarios
from pages.login_page import LoginPage
from pages.tasks_page import TasksPage

scenarios("../features/login.feature")


@given("I am on the login page")
def on_login_page(login_page):
    pass


@when(parsers.parse('I login with username "{username}" and password "{password}"'))
def login(login_page, username, password):
    login_page.login(username, password)


@when(parsers.parse('I enter username "{username}"'))
def enter_username(login_page, username):
    login_page.enter_username(username)


@when(parsers.parse('I enter password "{password}"'))
def enter_password(login_page, password):
    login_page.enter_password(password)


@when("I click sign in")
def click_sign_in(login_page):
    login_page.click_sign_in()


@when("I click logout")
def click_logout(login_page):
    tasks = TasksPage(login_page.driver)
    tasks.click_logout()


@then("I should be redirected to the tasks page")
def redirected_to_tasks(login_page):
    login_page.login_should_succeed()


@then(parsers.parse('the welcome message should show "{username}"'))
def welcome_message(login_page, username):
    tasks = TasksPage(login_page.driver)
    actual = tasks.get_welcome_username()
    assert actual == username, f"Expected '{username}', got '{actual}'"


@then(parsers.parse('the page title should be "{title}"'))
def check_title(login_page, title):
    actual = login_page.get_title()
    assert actual == title, f"Expected '{title}', got '{actual}'"


@then("the username field should be visible")
def username_visible(login_page):
    assert login_page.is_visible(login_page.USERNAME)


@then("the password field should be visible")
def password_visible(login_page):
    assert login_page.is_visible(login_page.PASSWORD)


@then(parsers.parse('the error message should be "{message}"'))
def check_error(login_page, message):
    assert login_page.is_error_visible(), "Error message not visible"
    actual = login_page.get_error_message()
    assert actual == message, f"Expected '{message}', got '{actual}'"
