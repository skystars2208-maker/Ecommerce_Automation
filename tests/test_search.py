import time
from pages.search_page import SearchPage


def test_search_product(driver):

    search_page = SearchPage(driver)

    driver.get("https://demowebshop.tricentis.com")

    search_page.enter_product_name("Laptop")

    search_page.click_search()
    time.sleep(3)

    assert "search" in driver.current_url