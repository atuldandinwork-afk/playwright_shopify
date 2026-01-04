from .base_page import BasePage

class CheckoutPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.email = page.get_by_label("Email")
        self.first_name = page.get_by_label("First name")
        self.last_name = page.get_by_label("Last name")
        self.address = page.get_by_label("Address")
        self.city = page.get_by_label("City")

    def fill_shipping_info(self, email, first, last, address, city):
        self.email.fill(email)
        self.first_name.fill(first)
        self.last_name.fill(last)
        self.address.fill(address)
        self.city.fill(city)
        return self
