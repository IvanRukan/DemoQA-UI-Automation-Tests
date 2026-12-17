import logging
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException


class Tabs:
    logger = logging.getLogger(__name__)

    @staticmethod
    def get_window_handles(driver):
        handles = driver.window_handles
        Tabs.logger.debug(f"Current window handles: {handles}")
        return handles


    @staticmethod
    def switch_to_window(driver, handle):
        driver.switch_to.window(handle)
        Tabs.logger.info(f"Switched to window with handle {handle}")

    @staticmethod
    def close_current_window(driver):
        driver.close()
        Tabs.logger.info("Closed current window")

    @staticmethod
    def wait_for_new_window(driver, timeout, old_handles):
        try:
            wait = WebDriverWait(driver, timeout)
            wait.until(lambda d: len(d.window_handles) > len(old_handles))
            new_handles = [h for h in driver.window_handles if h not in old_handles]
            if not new_handles:
                raise Exception("No new window handle found")
            new_handle = new_handles[0]
            Tabs.logger.info(f"New window opened with handle {new_handle}")
            return new_handle
        except TimeoutException:
            Tabs.logger.error(f"New window not opened after {timeout}s")
            raise
