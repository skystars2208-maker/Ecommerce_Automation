from pages.login_page import LoginPage


def test_valid_login(driver, registered_user):

    login_page = LoginPage(driver)

    login_page.open()

    login_page.login(
        registered_user["email"],
        registered_user["password"]
    )

    assert "logout" in driver.page_source.lower()