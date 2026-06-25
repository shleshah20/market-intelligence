from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium.common.exceptions import TimeoutException

from src.utils.logger import logger


class BaseScraper:

    def __init__(self, driver):

        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open(self, url):

        logger.info(f"Opening {url}")

        self.driver.get(url)

    def wait_for(self, locator):

        try:

            return self.wait.until(
                EC.presence_of_element_located(locator)
            )

        except TimeoutException:

            logger.error("Element not found")

            return None