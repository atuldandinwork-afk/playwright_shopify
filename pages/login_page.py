from .base_page import BasePage

class LoginPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        # Use Playwright-recommended locators
        self.email_input = page.get_by_label("Email")  # Finds input with label "Email"
        self.password_input = page.get_by_label("Password")  # Finds input with label "Password"
        self.submit_button = page.get_by_role("button", name="Sign in")  # Finds button by role/name

    def load(self):
        self.page.goto("https://sauce-demo.myshopify.com/account/login")
        self.page.wait_for_load_state("domcontentloaded")
        return self

    def enter_username(self, username):
        self.email_input.fill(username)
        return self

    def enter_password(self, password):
        self.password_input.fill(password)
        return self

    def submit_login(self):
        self.submit_button.click()
        return self
