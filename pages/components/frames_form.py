from selenium.webdriver.common.by import By
from elements.base_element import BaseElement
from framework.browser.browser import Browser
from pages.base_form import BaseForm


class FramesForm(BaseForm):

    _FRAMES_HEADER  = (By.XPATH, '//*[contains(@class, "text-center") and contains(text(), "Frames")]')
    _TOP_FRAME = (By.XPATH, '//iframe[@id="frame1"]')
    _BOTTOM_FRAME = (By.XPATH, '//iframe[@id="frame2"]')
    _FRAME_TEXT = (By.XPATH, "//body")

    def __init__(self):
        unique_element = BaseElement(self._FRAMES_HEADER, 'Frames header')
        name = 'Frames form'
        super().__init__(unique_element, name)
        self.frame_text = BaseElement(self._FRAME_TEXT, 'Frame text')

    def get_top_frame_text(self):
        with Browser.get_instance().frame_scope(self._TOP_FRAME):
            return self.frame_text.get_text()

    def get_bottom_frame_text(self):
        with Browser.get_instance().frame_scope(self._BOTTOM_FRAME):
            return self.frame_text.get_text()

    @staticmethod
    def return_to_main():
        Browser.get_instance().switch_to_default_content()
