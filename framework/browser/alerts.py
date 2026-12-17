from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import logging

class Alerts:

    logger = logging.getLogger(__name__)

    @staticmethod
    def _wait_for_alert(driver, timeout):
        try:
            WebDriverWait(driver, timeout).until(EC.alert_is_present())
            Alerts.logger.info(f'Waiting for alert...')
            return driver.switch_to.alert
        except TimeoutException:
            Alerts.logger.error(f"Alert not present after {timeout} seconds")
            raise

    @staticmethod
    def accept(driver, timeout):
        Alerts.logger.info("Accepting alert")
        alert = Alerts._wait_for_alert(driver, timeout)
        text = alert.text
        alert.accept()
        Alerts.logger.info(f"Alert accepted with text: '{text}'")

    @staticmethod
    def get_text(driver, timeout):
        Alerts.logger.info("Getting alert text")
        alert = Alerts._wait_for_alert(driver, timeout)
        text = alert.text
        Alerts.logger.info(f"Alert text: '{text}'")
        return text

    @staticmethod
    def send_keys(driver, text, timeout):
        Alerts.logger.info(f"Sending keys to alert: '{text}'")
        alert = Alerts._wait_for_alert(driver, timeout)
        alert.send_keys(text)
        alert.accept()
        Alerts.logger.info("Keys sent and alert accepted")
