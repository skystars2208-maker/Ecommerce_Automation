import pytest
import random

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from pages.registration_page import RegistrationPage


# -----------------------------
# Driver Fixture
# -----------------------------
@pytest.fixture()
def driver():

    options = webdriver.ChromeOptions()

    # Disable Chrome save address/password popups
    options.add_experimental_option(
        "prefs",
        {
            "autofill.profile_enabled": False,
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
        },
    )

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options,
    )

    driver.maximize_window()
    driver.get("https://demowebshop.tricentis.com/")

    yield driver

    driver.quit()


# -----------------------------
# Registered User Fixture
# -----------------------------
@pytest.fixture()
def registered_user(driver):

    register_page = RegistrationPage(driver)

    register_page.open()
    register_page.select_gender()

    email = f"tester{random.randint(1000,9999)}@gmail.com"
    password = "Test@123"

    register_page.enter_first_name("Rifa")
    register_page.enter_last_name("Hasi")
    register_page.enter_email(email)
    register_page.enter_password(password)
    register_page.enter_confirm_password(password)

    register_page.click_register()

    return {
        "email": email,
        "password": password
    }