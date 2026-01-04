from .base_page import BasePage

class CartPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.checkout_button = page.get_by_role("button", name="Check out")

    def proceed_to_checkout(self):
        self.checkout_button.click()
        return self
