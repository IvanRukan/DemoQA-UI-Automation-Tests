from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import logging


class Frames:

    logger = logging.getLogger(__name__)
    @staticmethod
    def switch_to_frame_by_element(driver, frame_locator, timeout):
        try:
            WebDriverWait(driver, timeout).until(
                EC.frame_to_be_available_and_switch_to_it(frame_locator)
            )
            Frames.logger.info(f"Successfully switched to frame: {frame_locator}")
        except TimeoutException:
            Frames.logger.error(f"Timed out waiting for frame: {frame_locator}")
            raise

    @staticmethod
    def switch_to_default_content(driver):
        driver.switch_to.default_content()
        Frames.logger.info("Switched to default content")
