from .base_page import BasePage

class ProductsPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.first_product = page.locator("a[href*='/products/']").first
        self.add_to_cart_button = page.get_by_role("button", name="Add to cart")
        self.cart_link = page.get_by_role("link", name="Cart").first

    def open(self):
        self.page.goto("https://sauce-demo.myshopify.com/")
        self.page.wait_for_load_state("domcontentloaded")
        return self

    def select_first_product(self):
        self.first_product.click()
        return self

    def add_to_cart(self):
        self.add_to_cart_button.click()
        return self

    def go_to_cart(self):
        self.cart_link.click()
        return self
