import os
from pages.base_page import BasePage

BASE_URL = os.environ.get("BASE_URL", "http://localhost:8080")


class LoginPage(BasePage):

    USERNAME  = "#username"
    PASSWORD  = "#password"
    LOGIN_BTN = "#login-btn"
    ERROR_MSG = "#error-msg"

    def open_login_page(self):
        self.page.context.clear_cookies()
        self.open(f"{BASE_URL}/login.html")
        self.page.wait_for_selector(self.LOGIN_BTN)

    def enter_username(self, username):
        self.type_text(self.USERNAME, username)

    def enter_password(self, password):
        self.type_text(self.PASSWORD, password)

    def click_sign_in(self):
        self.click(self.LOGIN_BTN)

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_sign_in()

    def get_error_message(self):
        return self.get_text(self.ERROR_MSG)

    def is_error_visible(self):
        return self.is_visible(self.ERROR_MSG)

    def login_should_succeed(self):
        self.wait_for_url("tasks.html")