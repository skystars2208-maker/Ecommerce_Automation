from pages.login_page import LoginPage
from pages.search_page import SearchPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
import time


def test_checkout(driver, registered_user):

    login_page = LoginPage(driver)
    search_page = SearchPage(driver)
    cart_page = CartPage(driver)
    checkout_page = CheckoutPage(driver)

    # Login
    login_page.open()
    login_page.login(
        registered_user["email"],
        registered_user["password"]
    )

    # Search Product
    search_page.enter_product_name("Laptop")
    search_page.click_search()

    # Add Product
    cart_page.add_to_cart()

    # Open Cart
    cart_page.open_cart()

    # Checkout
    checkout_page.accept_terms()
    checkout_page.click_checkout()

    # Billing Address
    checkout_page.select_country("India")
    checkout_page.enter_city("Chennai")
    checkout_page.enter_address1("Anna Nagar")
    checkout_page.enter_zipcode("600001")
    checkout_page.enter_phone("9876543210")
    checkout_page.click_billing_continue()

    # Shipping Address
    time.sleep(2)
    checkout_page.click_shipping_continue()

    # Shipping Method
    time.sleep(2)
    checkout_page.click_shipping_method_continue()

    # Payment Method
    time.sleep(2)
    checkout_page.click_payment_method_continue()

    # Payment Information
    time.sleep(2)
    checkout_page.click_payment_info_continue()

    # Confirm Order
    time.sleep(2)
    checkout_page.click_confirm_order()

    # Verification
    assert (
        checkout_page.get_order_success_message()
        == "Your order has been successfully processed!"
    )