import time
from pages.search_page import SearchPage
from pages.cart_page import CartPage


def test_add_product_to_cart(driver):

    search_page = SearchPage(driver)
    cart_page = CartPage(driver)

    driver.get("https://demowebshop.tricentis.com")

    search_page.enter_product_name("Laptop")
    search_page.click_search()

    cart_page.add_to_cart()

    cart_page.open_cart()
    time.sleep(3)

    assert "cart" in driver.current_url