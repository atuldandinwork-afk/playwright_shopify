import logging
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

logger = logging.getLogger(__name__)

def test_shopify_checkout(browser_context):
    logger.info("Starting Shopify UI flow (no login)")
    page = browser_context.new_page()

    product_page = ProductsPage(page)
    product_page.open() \
                .select_first_product() \
                .add_to_cart() \
                .go_to_cart()

    logger.info("Product added to cart and navigated to cart")

    cart_page = CartPage(page)
    cart_page.proceed_to_checkout()
    logger.info("Proceeded to checkout")

    checkout_page = CheckoutPage(page)
    checkout_page.fill_shipping_info(
        email="test@example.com",
        first="Test",
        last="User",
        address="123 Demo Street",
        city="Mumbai"
    )
    logger.info("Filled checkout information")

    page.wait_for_timeout(3000)
    logger.info("Checkout page loaded successfully")
