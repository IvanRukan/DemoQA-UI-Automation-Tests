from selenium.webdriver.common.by import By
from elements.base_element import BaseElement
from framework.browser.browser import Browser
from pages.base_form import BaseForm


class NestedFramesForm(BaseForm):

    _NESTED_FRAMES_HEADER = (By.XPATH, '//*[contains(@class, "text-center") and contains(text(), "Nested Frames")]')
    _PARENT_FRAME = (By.XPATH, '//iframe[@id="frame1"]')
    _CHILD_FRAME = (By.XPATH, "//iframe[contains(@srcdoc, 'Child')]")
    _FRAME_TEXT = (By.XPATH, "//body")

    def __init__(self):
        unique_element = BaseElement(self._NESTED_FRAMES_HEADER, 'Nested Frames Header')
        name = 'Nested Frames Form'
        super().__init__(unique_element, name)
        self.parent_frame = BaseElement(self._PARENT_FRAME, 'Parent Frame')
        self.child_frame = BaseElement(self._CHILD_FRAME, 'Child Frame')
        self.frame_text = BaseElement(self._FRAME_TEXT, 'Frame text')

    def get_parent_frame_text(self):
        with Browser.get_instance().frame_scope(self._PARENT_FRAME):
            return self.frame_text.get_text()

    def get_child_frame_text(self):
        with Browser.get_instance().frame_scope(self._PARENT_FRAME):
            with Browser.get_instance().frame_scope(self._CHILD_FRAME):
                return self.frame_text.get_text()

    @staticmethod
    def return_to_main():
        Browser.get_instance().switch_to_default_content()
