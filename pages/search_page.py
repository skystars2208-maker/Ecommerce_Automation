from selenium.webdriver.common.by import By


class SearchPage:

    def __init__(self, driver):
        self.driver = driver

        # Locators
        self.SEARCH_BOX = (By.ID, "small-searchterms")
        self.SEARCH_BUTTON = (By.CSS_SELECTOR, "input.button-1.search-box-button")

    def enter_product_name(self, product_name):
        self.driver.find_element(*self.SEARCH_BOX).send_keys(product_name)

    def click_search(self):
        self.driver.find_element(*self.SEARCH_BUTTON).click()