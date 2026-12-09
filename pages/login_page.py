from playwright.sync_api import Page


class LoginPage:

    def __init__(self, page: Page):
        self.page = page

        # Locators
        self.username_input = page.locator("#username")
        self.password_input = page.locator("#password")
        self.login_button = page.locator("button[type='submit']")

    # Open login page
    def open(self):
        self.page.goto("https://the-internet.herokuapp.com/login")

    # Login action
    def login(self, username, password):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()
    def get_flash_message(self):
        return self.page.locator("#flash").inner_text()


