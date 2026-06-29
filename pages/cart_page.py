from selenium.webdriver.common.by import By


class CartPage:

    def __init__(self, driver):
        self.driver = driver

        # Locators
        self.ADD_TO_CART_BUTTON = (
            By.CSS_SELECTOR,
            "input.button-2.product-box-add-to-cart-button"
        )

        self.SHOPPING_CART_LINK = (
            By.CLASS_NAME,
            "ico-cart"
        )

    def add_to_cart(self):
        self.driver.find_element(*self.ADD_TO_CART_BUTTON).click()

    def open_cart(self):
        self.driver.find_element(*self.SHOPPING_CART_LINK).click()