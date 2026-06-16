from pages.base_page import BasePage

BASE_URL = "http://localhost:8080"


class TasksPage(BasePage):

    # Selectors
    TASK_INPUT       = "#task-input"
    ADD_BTN          = "#add-btn"
    TASK_COUNT       = "#task-count"
    ERROR_MSG        = "#error-msg"
    EMPTY_STATE      = "#empty-state"
    LOGOUT_BTN       = "#logout-btn"
    USERNAME_DISPLAY = "#username-display"

    def is_loaded(self):
        self.wait_for_url("tasks.html")
        self.page.wait_for_selector(self.LOGOUT_BTN)

    def get_welcome_username(self):
        return self.get_text(self.USERNAME_DISPLAY)

    def add_task(self, task_text):
        self.type_text(self.TASK_INPUT, task_text)
        self.click(self.ADD_BTN)

    def add_task_with_enter(self, task_text):
        self.type_text(self.TASK_INPUT, task_text)
        self.page.press(self.TASK_INPUT, "Enter")

    def delete_task(self, task_text):
        self.page.click(
            f"xpath=//span[@class='task-text'][normalize-space()='{task_text}']"
            f"/../button[@class='delete-btn']"
        )

    def toggle_done(self, task_text):
        self.page.click(
            f"xpath=//span[@class='task-text'][normalize-space()='{task_text}']"
            f"/../input[@type='checkbox']"
        )

    def is_task_present(self, task_text):
        return self.page.locator(
            f"xpath=//span[@class='task-text'][normalize-space()='{task_text}']"
        ).count() > 0

    def get_task_count(self):
        return int(self.get_text(self.TASK_COUNT))

    def get_input_value(self):
        return self.get_value(self.TASK_INPUT)

    def is_error_visible(self):
        return self.is_visible(self.ERROR_MSG)

    def is_empty_state_visible(self):
        return self.is_visible(self.EMPTY_STATE)

    def is_task_done(self, task_text):
        row = self.page.locator(
            f"xpath=//span[@class='task-text'][normalize-space()='{task_text}']/.."
        )
        return "done" in (row.get_attribute("class") or "")

    def click_logout(self):
        self.click(self.LOGOUT_BTN)
        self.wait_for_url("login.html")
