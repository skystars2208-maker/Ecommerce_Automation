from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckoutPage:

    def __init__(self, driver):
        self.driver = driver

        # ---------------- Cart ----------------
        self.TERMS_OF_SERVICE = (By.ID, "termsofservice")
        self.CHECKOUT_BUTTON = (By.ID, "checkout")

        # ---------------- Billing Address ----------------
        self.COUNTRY = (By.ID, "BillingNewAddress_CountryId")
        self.CITY = (By.ID, "BillingNewAddress_City")
        self.ADDRESS1 = (By.ID, "BillingNewAddress_Address1")
        self.ZIPCODE = (By.ID, "BillingNewAddress_ZipPostalCode")
        self.PHONE = (By.ID, "BillingNewAddress_PhoneNumber")

        self.BILLING_CONTINUE = (
            By.CSS_SELECTOR,
            "input.button-1.new-address-next-step-button"
        )

        # ---------------- Shipping Address ----------------
        self.PICKUP_CHECKBOX = (By.ID, "PickUpInStore")

        self.SHIPPING_CONTINUE = (
            By.XPATH,
            "//input[@onclick='Shipping.save()']"
        )

        # ---------------- Shipping Method ----------------
        self.SHIPPING_METHOD_CONTINUE = (
            By.XPATH,
            "//input[@onclick='ShippingMethod.save()']"
        )

        # ---------------- Payment Method ----------------
        self.PAYMENT_METHOD_CONTINUE = (
            By.XPATH,
            "//input[@onclick='PaymentMethod.save()']"
        )

        # ---------------- Payment Information ----------------
        self.PAYMENT_INFO_CONTINUE = (
            By.XPATH,
            "//input[@onclick='PaymentInfo.save()']"
        )

        # ---------------- Confirm Order ----------------
        self.CONFIRM_ORDER = (
            By.XPATH,
            "//input[@onclick='ConfirmOrder.save()']"
        )

        # ---------------- Order Success ----------------
        self.ORDER_SUCCESS = (
            By.CSS_SELECTOR,
            "div.title strong"
        )

    # =====================================================
    # Cart
    # =====================================================

    def accept_terms(self):
        self.driver.find_element(*self.TERMS_OF_SERVICE).click()

    def click_checkout(self):
        self.driver.find_element(*self.CHECKOUT_BUTTON).click()

    # =====================================================
    # Billing
    # =====================================================

    def select_country(self, country):
        Select(
            self.driver.find_element(*self.COUNTRY)
        ).select_by_visible_text(country)

    def enter_city(self, city):
        self.driver.find_element(*self.CITY).send_keys(city)

    def enter_address1(self, address):
        self.driver.find_element(*self.ADDRESS1).send_keys(address)

    def enter_zipcode(self, zipcode):
        self.driver.find_element(*self.ZIPCODE).send_keys(zipcode)

    def enter_phone(self, phone):
        self.driver.find_element(*self.PHONE).send_keys(phone)

    def click_billing_continue(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.BILLING_CONTINUE)
        ).click()

    # =====================================================
    # Shipping Address
    # =====================================================

    def click_shipping_continue(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.SHIPPING_CONTINUE)
        ).click()

    def click_pickup_checkbox(self):
        self.driver.find_element(*self.PICKUP_CHECKBOX).click()

    # =====================================================
    # Shipping Method
    # =====================================================

    def click_shipping_method_continue(self):
        button = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.SHIPPING_METHOD_CONTINUE)
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            button
        )

        self.driver.execute_script(
            "arguments[0].click();",
            button
        )

    # =====================================================
    # Payment Method
    # =====================================================

    def click_payment_method_continue(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.PAYMENT_METHOD_CONTINUE)
        ).click()

    # =====================================================
    # Payment Information
    # =====================================================

    def click_payment_info_continue(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.PAYMENT_INFO_CONTINUE)
        ).click()

    # =====================================================
    # Confirm Order
    # =====================================================

    def click_confirm_order(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.CONFIRM_ORDER)
        ).click()

    # =====================================================
    # Success Message
    # =====================================================

    def get_order_success_message(self):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.ORDER_SUCCESS)
        ).text