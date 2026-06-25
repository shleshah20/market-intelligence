import time

from src.utils.logger import logger


class ScrollHelper:

    def __init__(self, driver):

        self.driver = driver

    def scroll_once(self):

        self.driver.execute_script(
            "window.scrollTo(0, document.body.scrollHeight);"
        )

        time.sleep(2)

    def scroll_until_height_changes(self):

        old_height = self.driver.execute_script(
            "return document.body.scrollHeight"
        )

        self.scroll_once()

        new_height = self.driver.execute_script(
            "return document.body.scrollHeight"
        )

        logger.info(f"{old_height} -> {new_height}")

        return new_height != old_height