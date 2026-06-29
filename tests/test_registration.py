import pytest
import random

from pages.registration_page import RegistrationPage


def test_successful_registration(driver):

    register_page = RegistrationPage(driver)

    register_page.open()
    register_page.select_gender()

    email = f"tester{random.randint(1000,9999)}@gmail.com"
    print(email)

    register_page.enter_first_name("Rifa")
    register_page.enter_last_name("Hasi")
    register_page.enter_email(email)
    register_page.enter_password("Test@123")
    register_page.enter_confirm_password("Test@123")

    register_page.click_register()

    assert "registerresult" in driver.current_url