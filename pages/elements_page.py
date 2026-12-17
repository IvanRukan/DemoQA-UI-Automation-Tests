from selenium.webdriver.common.by import By
from pages.base_form import BaseForm
from elements.base_element import BaseElement
from pages.components.left_menu import LeftMenu
from pages.components.web_tables_form import WebTablesForm
from pages.components.registration_form import RegistrationForm


class ElementsPage(BaseForm):

    _WEB_TABLES_CONTAINER = (By.XPATH, '//*[contains(@class, "menu-list")]//*[contains(text(), "Web Tables")]')

    def __init__(self):
        unique_element = BaseElement(self._WEB_TABLES_CONTAINER, 'Web tables container')
        name = 'Elements page'
        super().__init__(unique_element, name)
        self.left_menu = LeftMenu()
        self.web_tables_form = WebTablesForm()
        self.registration_form = RegistrationForm()
