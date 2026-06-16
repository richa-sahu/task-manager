class BasePage:

    def __init__(self, page):
        self.page = page

    def open(self, url):
        self.page.goto(url)

    def get_title(self):
        return self.page.title()

    def get_current_url(self):
        return self.page.url

    def click(self, selector):
        self.page.click(selector)

    def type_text(self, selector, text):
        self.page.fill(selector, text)

    def get_text(self, selector):
        return self.page.inner_text(selector)

    def get_value(self, selector):
        return self.page.input_value(selector)

    def is_visible(self, selector):
        return self.page.is_visible(selector)

    def wait_for_url(self, pattern):
        self.page.wait_for_url(f"**/{pattern}")

    def reload(self):
        self.page.reload()
