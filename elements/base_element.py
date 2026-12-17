import logging
from framework.browser.browser import Browser

class BaseElement:
    def __init__(self, locator, name):
        self.locator = locator
        self.name = name
        self.logger = logging.getLogger(self.__class__.__name__)

    def click(self):
        self.logger.info(f'Clicking on "{self.name}"')
        Browser.get_instance().click(self.locator)

    def get_text(self):
        self.logger.info(f'Getting text from "{self.name}"')
        text = Browser.get_instance().get_text_ensured(self.locator)
        self.logger.info(f'Got text: "{text}" from "{self.name}"')
        return text

    def is_displayed(self):
        result = Browser.get_instance().is_displayed(self.locator)
        self.logger.debug(f'Checked "{self.name}" is displayed: {result}')
        return result

    def wait_for_not_displayed(self):
        Browser.get_instance().wait_for_invisibility(self.locator)
