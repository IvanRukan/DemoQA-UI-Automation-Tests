from selenium.webdriver.common.by import By
from pages.base_form import BaseForm
from elements.base_element import BaseElement
from pages.components.alerts_form import AlertsForm
from pages.components.frames_form import FramesForm
from pages.components.left_menu import LeftMenu
from pages.components.nested_frames_form import NestedFramesForm
from pages.components.browser_windows_form import BrowserWindowsForm
from pages.components.links_form import LinksForm


class AlertsWindowsPage(BaseForm):

    _ALERTS_FRAME_WINDOWS_CONTAINER = (By.XPATH, '//*[contains(@class, "menu-list")]//*[contains(text(), "Alerts")]')

    def __init__(self):
        unique_element = BaseElement(self._ALERTS_FRAME_WINDOWS_CONTAINER, 'Alerts & frame & windows container')
        name = 'Alerts Frames Windows Page'
        super().__init__(unique_element, name)
        self.alerts_form = AlertsForm()
        self.left_menu = LeftMenu()
        self.nested_frames_form = NestedFramesForm()
        self.frames_form = FramesForm()
        self.browser_windows_form = BrowserWindowsForm()
        self.links_form = LinksForm()
