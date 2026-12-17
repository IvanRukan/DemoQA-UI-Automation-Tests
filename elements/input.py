from elements.base_element import BaseElement
from framework.browser.browser import Browser


class Input(BaseElement):

    def type(self, text):
       Browser.get_instance().type(self.locator, text)
