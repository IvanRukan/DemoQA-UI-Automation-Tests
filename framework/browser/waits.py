from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class Waits:

    @staticmethod
    def visibility(driver, locator, timeout):
        wait = WebDriverWait(driver, timeout)
        return wait.until(EC.visibility_of_element_located(locator))

    @staticmethod
    def clickable(driver, locator, timeout):
        wait = WebDriverWait(driver, timeout)
        return wait.until(EC.element_to_be_clickable(locator))

    @staticmethod
    def text_not_empty(driver, locator, timeout):
        wait = WebDriverWait(driver, timeout)
        return wait.until(lambda d: d.find_element(*locator).text.strip() != "" and d.find_element(*locator).text)

    @staticmethod
    def visibility_of_all_elements(driver, locator, timeout):
        wait = WebDriverWait(driver, timeout)
        return wait.until(EC.visibility_of_all_elements_located(locator))

    @staticmethod
    def invisibility(driver, locator, timeout):
        wait = WebDriverWait(driver, timeout)
        return wait.until(EC.invisibility_of_element_located(locator))
