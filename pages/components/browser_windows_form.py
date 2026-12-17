from selenium.webdriver.common.by import By
from elements.base_element import BaseElement
from pages.base_form import BaseForm
from elements.button import Button


class BrowserWindowsForm(BaseForm):

    _BROWSER_WINDOWS_CONTAINER = (By.XPATH, '//*[@id="browserWindows"]')
    _NEW_TAB_BUTTON = (By.XPATH, '//*[@id="tabButton"]')

    def __init__(self):
        unique_element = BaseElement(self._BROWSER_WINDOWS_CONTAINER, 'Browser Windows container')
        name = 'Browser Windows Form'
        super().__init__(unique_element, name)
        self.new_tab_button = Button(self._NEW_TAB_BUTTON, 'New tab button')

    def click_new_tab_button(self):
        self.new_tab_button.click()
