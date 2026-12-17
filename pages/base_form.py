import logging


class BaseForm:
    def __init__(self, unique_element, name):
        self.logger = logging.getLogger(self.__class__.__name__)
        self.unique_element = unique_element
        self.name = name

    def is_opened(self):
        self.logger.debug(f'Opening "{self.name}"')
        return self.unique_element.is_displayed()
