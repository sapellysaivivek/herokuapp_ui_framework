from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.loggers import get_logger

logger = get_logger(__name__)


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def find(self, locator):
        logger.info(f"Finding element: {locator}")
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    def click(self, locator):
        logger.info(f"Clicking element: {locator}")
        element = self.find(locator)
        element.click()

    def type(self, locator, text):
        logger.info(f"Typing into element: {locator}")
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        logger.info(f"Getting text from element: {locator}")
        element = self.find(locator)
        return element.text