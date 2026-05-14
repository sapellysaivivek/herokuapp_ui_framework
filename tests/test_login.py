from pages.login_page import LoginPage
from config.config import BASE_URL

def test_valid_login(driver):

    driver.get(BASE_URL)

    login_page = LoginPage(driver)

    login_page.login("tomsmith", "SuperSecretPassword!")

    assert "Secure Area" in driver.page_source