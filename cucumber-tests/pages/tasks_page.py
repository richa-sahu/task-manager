from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage

BASE_URL = "http://localhost:8080"


class TasksPage(BasePage):

    # Locators
    TASK_INPUT       = (By.ID, "task-input")
    ADD_BTN          = (By.ID, "add-btn")
    TASK_COUNT       = (By.ID, "task-count")
    ERROR_MSG        = (By.ID, "error-msg")
    EMPTY_STATE      = (By.ID, "empty-state")
    LOGOUT_BTN       = (By.ID, "logout-btn")
    USERNAME_DISPLAY = (By.ID, "username-display")

    def is_loaded(self):
        self.wait_for_url_contains("tasks.html")
        self.find_visible(self.LOGOUT_BTN)

    def get_welcome_username(self):
        return self.get_text(self.USERNAME_DISPLAY)

    def add_task(self, task_text):
        self.type_text(self.TASK_INPUT, task_text)
        self.click(self.ADD_BTN)

    def add_task_with_enter(self, task_text):
        el = self.find_visible(self.TASK_INPUT)
        el.clear()
        el.send_keys(task_text + Keys.RETURN)

    def delete_task(self, task_text):
        locator = (By.XPATH,
            f"//span[@class='task-text'][normalize-space()='{task_text}']"
            f"/../button[@class='delete-btn']")
        self.click(locator)

    def toggle_done(self, task_text):
        locator = (By.XPATH,
            f"//span[@class='task-text'][normalize-space()='{task_text}']"
            f"/../input[@type='checkbox']")
        self.click(locator)

    def is_task_present(self, task_text):
        locator = (By.XPATH,
            f"//span[@class='task-text'][normalize-space()='{task_text}']")
        elements = self.find_all(locator)
        return len(elements) > 0

    def get_task_count(self):
        return int(self.get_text(self.TASK_COUNT))

    def get_input_value(self):
        return self.get_value(self.TASK_INPUT)

    def is_error_visible(self):
        return self.is_visible(self.ERROR_MSG)

    def is_empty_state_visible(self):
        return self.is_visible(self.EMPTY_STATE)

    def is_task_done(self, task_text):
        locator = (By.XPATH,
            f"//span[@class='task-text'][normalize-space()='{task_text}']/..")
        row = self.find(locator)
        return "done" in (row.get_attribute("class") or "")

    def click_logout(self):
        self.click(self.LOGOUT_BTN)
        self.wait_for_url_contains("login.html")
