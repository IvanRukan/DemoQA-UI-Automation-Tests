from selenium.common.exceptions import TimeoutException
from framework.browser.waits import Waits


class Actions:

    @staticmethod
    def click(driver, locator, timeout):
        element = Waits.clickable(driver, locator, timeout)
        element.click()

    @staticmethod
    def type(driver, locator, text, timeout):
        element = Waits.visibility(driver, locator, timeout)
        element.clear()
        element.send_keys(text)

    @staticmethod
    def is_displayed(driver, locator, timeout):
        try:
            element = Waits.visibility(driver, locator, timeout)
            return element.is_displayed()
        except TimeoutException:
            return False

    @staticmethod
    def get_text_ensured(driver, locator, timeout):
        return Waits.text_not_empty(driver, locator, timeout)

    @staticmethod
    def get_elements_visible(driver, locator, timeout):
        return Waits.visibility_of_all_elements(driver, locator, timeout)
