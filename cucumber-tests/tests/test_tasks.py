import pytest
from pytest_bdd import given, when, then, parsers, scenarios
from pages.login_page import LoginPage
from pages.tasks_page import TasksPage

scenarios("../features/tasks.feature")


@given(parsers.parse('I am logged in as "{username}" with password "{password}"'))
def logged_in(tasks_page):
    pass


@given(parsers.parse('I have added the task "{task_text}"'))
def pre_add_task(tasks_page, task_text):
    tasks_page.add_task(task_text)


@then("the tasks page should be loaded")
def tasks_loaded(tasks_page):
    tasks_page.is_loaded()


@then(parsers.parse('the welcome message should show "{username}"'))
def welcome_message(tasks_page, username):
    actual = tasks_page.get_welcome_username()
    assert actual == username, f"Expected '{username}', got '{actual}'"


@when(parsers.parse('I add the task "{task_text}"'))
def add_task(tasks_page, task_text):
    tasks_page.add_task(task_text)


@when(parsers.parse('I add the task "{task_text}" using the Enter key'))
def add_task_enter(tasks_page, task_text):
    tasks_page.add_task_with_enter(task_text)


@when("I click the add button without entering text")
def click_add_empty(tasks_page):
    tasks_page.type_text(tasks_page.TASK_INPUT, "")
    tasks_page.click(tasks_page.ADD_BTN)


@when(parsers.parse('I delete the task "{task_text}"'))
def delete_task(tasks_page, task_text):
    tasks_page.delete_task(task_text)


@when(parsers.parse('I mark "{task_text}" as done'))
def mark_done(tasks_page, task_text):
    tasks_page.toggle_done(task_text)


@then(parsers.parse('the task "{task_text}" should be in the list'))
def task_in_list(tasks_page, task_text):
    assert tasks_page.is_task_present(task_text), \
        f"Task '{task_text}' not found in list"


@then(parsers.parse('the task "{task_text}" should not be in the list'))
def task_not_in_list(tasks_page, task_text):
    assert not tasks_page.is_task_present(task_text), \
        f"Task '{task_text}' unexpectedly in list"


@then(parsers.parse('the task count should be {count:d}'))
def task_count(tasks_page, count):
    actual = tasks_page.get_task_count()
    assert actual == count, f"Expected count {count}, got {actual}"


@then("the task input should be empty")
def input_empty(tasks_page):
    assert tasks_page.get_input_value() == ""


@then("the task error message should be visible")
def error_visible(tasks_page):
    assert tasks_page.is_error_visible()


@then("the empty state should be visible")
def empty_state(tasks_page):
    assert tasks_page.is_empty_state_visible()


@then(parsers.parse('the task "{task_text}" should be marked as done'))
def task_marked_done(tasks_page, task_text):
    assert tasks_page.is_task_done(task_text), \
        f"Task '{task_text}' is not marked as done"
