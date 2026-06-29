from selenium.webdriver.common.by import By


class RegistrationPage:

    def __init__(self, driver):
        self.driver = driver

        # Locators
        self.GENDER_FEMALE = (By.ID, "gender-female")
        self.FIRST_NAME = (By.ID, "FirstName")
        self.LAST_NAME = (By.ID, "LastName")
        self.EMAIL = (By.ID, "Email")
        self.PASSWORD = (By.ID, "Password")
        self.CONFIRM_PASSWORD = (By.ID, "ConfirmPassword")
        self.REGISTER_BUTTON = (By.ID, "register-button")

    def open(self):
        self.driver.get("https://demowebshop.tricentis.com/register")

    def select_gender(self):
        self.driver.find_element(*self.GENDER_FEMALE).click()
    def enter_first_name(self, first_name):
        self.driver.find_element(*self.FIRST_NAME).send_keys(first_name)

    def enter_last_name(self, last_name):
        self.driver.find_element(*self.LAST_NAME).send_keys(last_name)

    def enter_email(self, email):
        self.driver.find_element(*self.EMAIL).send_keys(email)

    def enter_password(self, password):
        self.driver.find_element(*self.PASSWORD).send_keys(password)

    def enter_confirm_password(self, password):
        self.driver.find_element(*self.CONFIRM_PASSWORD).send_keys(password)

    def click_register(self):
        self.driver.find_element(*self.REGISTER_BUTTON).click()