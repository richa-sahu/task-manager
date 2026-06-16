from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class BasePage:

    def __init__(self, driver, timeout=10):
        self.driver  = driver
        self.timeout = timeout
        self.wait    = WebDriverWait(driver, timeout)

    def open(self, url):
        self.driver.get(url)

    def get_title(self):
        return self.driver.title

    def get_current_url(self):
        return self.driver.current_url

    def find(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def find_all(self, locator):
        return self.driver.find_elements(*locator)

    def click(self, locator):
        self.find_clickable(locator).click()

    def type_text(self, locator, text):
        el = self.find_visible(locator)
        el.clear()
        el.send_keys(text)

    def get_text(self, locator):
        return self.find_visible(locator).text

    def get_value(self, locator):
        return self.find(locator).get_attribute("value")

    def is_visible(self, locator):
        try:
            return self.driver.find_element(*locator).is_displayed()
        except Exception:
            return False

    def wait_for_url_contains(self, text):
        self.wait.until(EC.url_contains(text))

    def delete_all_cookies(self):
        self.driver.delete_all_cookies()

    def refresh(self):
        self.driver.refresh()
