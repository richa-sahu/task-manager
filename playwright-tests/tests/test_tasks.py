import pytest
from pages.tasks_page import TasksPage

@pytest.mark.smoke
def test_tasks_page_loads(tasks_page):
    tasks_page.is_loaded()
    assert tasks_page.get_welcome_username() == "admin"

@pytest.mark.smoke
def test_add_single_task(tasks_page):
    tasks_page.add_task("Buy groceries")
    assert tasks_page.is_task_present("Buy groceries")
    assert tasks_page.get_task_count() == 1


def test_input_cleared_after_add(tasks_page):
    tasks_page.add_task("Read a book")
    assert tasks_page.get_input_value() == ""


def test_add_multiple_tasks(tasks_page):
    tasks_page.add_task("Task Alpha")
    tasks_page.add_task("Task Beta")
    tasks_page.add_task("Task Gamma")
    assert tasks_page.is_task_present("Task Alpha")
    assert tasks_page.is_task_present("Task Beta")
    assert tasks_page.is_task_present("Task Gamma")
    assert tasks_page.get_task_count() == 3


def test_add_task_with_enter_key(tasks_page):
    tasks_page.add_task_with_enter("Enter key task")
    assert tasks_page.is_task_present("Enter key task")


def test_empty_submit_shows_error(tasks_page):
    tasks_page.type_text(tasks_page.TASK_INPUT, "")
    tasks_page.click(tasks_page.ADD_BTN)
    assert tasks_page.is_error_visible()

@pytest.mark.smoke
def test_delete_a_task(tasks_page):
    tasks_page.add_task("Task to delete")
    tasks_page.delete_task("Task to delete")
    assert not tasks_page.is_task_present("Task to delete")
    assert tasks_page.get_task_count() == 0


def test_delete_one_leaves_others(tasks_page):
    tasks_page.add_task("First")
    tasks_page.add_task("Middle")
    tasks_page.add_task("Last")
    tasks_page.delete_task("Middle")
    assert tasks_page.is_task_present("First")
    assert not tasks_page.is_task_present("Middle")
    assert tasks_page.is_task_present("Last")
    assert tasks_page.get_task_count() == 2


def test_empty_state_when_all_deleted(tasks_page):
    tasks_page.add_task("Only task")
    tasks_page.delete_task("Only task")
    assert tasks_page.is_empty_state_visible()


def test_mark_task_as_done(tasks_page):
    tasks_page.add_task("Finish report")
    tasks_page.toggle_done("Finish report")
    assert tasks_page.is_task_done("Finish report")
