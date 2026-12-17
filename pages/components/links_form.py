from selenium.webdriver.common.by import By
from elements.base_element import BaseElement
from pages.base_form import BaseForm
from elements.button import Button

class LinksForm(BaseForm):

    _LINKS_CONTAINER = (By.XPATH, '//*[@id="linkWrapper"]')
    _HOME_LINK = (By.XPATH, '//a[@id="simpleLink"]')

    def __init__(self):
        unique_element = BaseElement(self._LINKS_CONTAINER, 'Links Container')
        name = 'Links Form'
        super().__init__(unique_element, name)
        self.home_link = Button(self._HOME_LINK, 'Home link')

    def click_home_link(self):
        self.home_link.click()
