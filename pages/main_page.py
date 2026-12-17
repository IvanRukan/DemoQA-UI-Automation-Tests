from selenium.webdriver.common.by import By
from pages.base_form import BaseForm
from elements.button import Button
from elements.base_element import BaseElement


class MainPage(BaseForm):

    _HOME_BUTTON = (By.XPATH, '//*[@class="home-banner"]')
    _ALERTS_BUTTON = (By.XPATH, '//*[contains(@href, "alerts")]')
    _ELEMENTS_BUTTON = (By.XPATH, '//*[contains(@href, "elements")]')

    def __init__(self):
        unique_element = BaseElement(self._HOME_BUTTON, 'Home banner')
        name = 'Main Page'
        super().__init__(unique_element, name)
        self.alerts_button = Button(self._ALERTS_BUTTON, 'Alerts Button')
        self.elements_button = Button(self._ELEMENTS_BUTTON, 'Elements button')

    def open_alerts(self):
        self.alerts_button.click()

    def open_elements(self):
        self.elements_button.click()
