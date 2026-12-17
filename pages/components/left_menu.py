from selenium.webdriver.common.by import By
from elements.base_element import BaseElement
from pages.base_form import BaseForm
from elements.button import Button


class LeftMenu(BaseForm):

    _LEFT_MENU_CONTAINER = (By.XPATH, '//*[contains(@class, "left-pannel")]')
    _ALERTS_SIDEBAR_BUTTON = (By.XPATH, '//*[contains(@href, "alerts")]')
    _NESTED_FRAMES_SIDEBAR_BUTTON = (By.XPATH, '//*[contains(@href, "nestedframes")]')
    _FRAMES_SIDEBAR_BUTTON = (By.XPATH, '//*[contains(@href, "frames") and not(contains(@href, "nested"))]')
    _WEB_TABLES_SIDEBAR_BUTTON = (By.XPATH, '//*[contains(@href, "webtables")]')
    _BROWSER_WINDOWS_SIDEBAR_BUTTON = (By.XPATH, '//*[contains(@href, "browser-windows")]')
    _ELEMENTS_SIDEBAR_BUTTON = (By.XPATH, '//*[contains(text(), "Elements")]')
    _LINKS_SIDEBAR_BUTTON = (By.XPATH, '//*[contains(@href, "links")]')

    def __init__(self):
        unique_element = BaseElement(self._LEFT_MENU_CONTAINER, 'Left menu container')
        name = 'Left menu'
        super().__init__(unique_element, name)
        self.alerts_sidebar_button = Button(self._ALERTS_SIDEBAR_BUTTON, 'Alerts sidebar button')
        self.nested_frames_sidebar_button = Button(self._NESTED_FRAMES_SIDEBAR_BUTTON, 'Nested Frames sidebar button')
        self.frames_sidebar_button = Button(self._FRAMES_SIDEBAR_BUTTON, 'Frames sidebar button')
        self.web_tables_sidebar_button = Button(self._WEB_TABLES_SIDEBAR_BUTTON, 'Web tables sidebar button')
        self.browser_windows_sidebar_button = Button(self._BROWSER_WINDOWS_SIDEBAR_BUTTON, 'Browser Windows sidebar button')
        self.elements_sidebar_button = Button(self._ELEMENTS_SIDEBAR_BUTTON, 'Elements sidebar button')
        self.links_sidebar_button = Button(self._LINKS_SIDEBAR_BUTTON, 'Links sidebar button')

    def click_alerts_sidebar(self):
        self.alerts_sidebar_button.click()

    def click_nested_frames_sidebar_button(self):
        self.nested_frames_sidebar_button.click()

    def click_frames_sidebar_button(self):
        self.frames_sidebar_button.click()

    def click_web_tables_sidebar_button(self):
        self.web_tables_sidebar_button.click()

    def click_browser_windows_sidebar_button(self):
        self.browser_windows_sidebar_button.click()

    def click_elements_sidebar_button(self):
        self.elements_sidebar_button.click()

    def click_links_sidebar_button(self):
        self.links_sidebar_button.click()
