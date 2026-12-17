from selenium.webdriver.common.by import By
from elements.base_element import BaseElement
from framework.browser.browser import Browser
from models.user import User
from pages.base_form import BaseForm
from elements.button import Button
from elements.input import Input


class WebTablesForm(BaseForm):

    _WEB_TABLES_HEADER = (By.XPATH, '//*[contains(@class, "text-center") and contains(text(), "Web Tables")]')
    _ADD_BUTTON = (By.XPATH, '//button[@id="addNewRecordButton"]')
    _SEARCH_INPUT = (By.XPATH, '//input[@id="searchBox"]')
    _SEARCH_BUTTON = (By.XPATH, '//button[@id="basic-addon2"]')
    _TABLE_ROW = (By.XPATH, '//table//tbody//tr')
    _TABLE_CELL = (By.XPATH, ".//td")
    _TABLE_HEADER = (By.XPATH, '//table//thead//th')
    _ACTION_COLUMN_NAME = "Action"

    def __init__(self):
        unique_element = BaseElement(self._WEB_TABLES_HEADER, 'Web Tables Header')
        name = 'Web Tables Form'
        super().__init__(unique_element, name)
        self.search_button = Button(self._SEARCH_BUTTON, 'Search button')
        self.search_input = Input(self._SEARCH_INPUT, 'Search input')
        self.add_button = Button(self._ADD_BUTTON, 'Add button')

    def click_add_button(self):
        self.add_button.click()

    def get_all_users(self):
        headers = Browser.get_instance().find_elements_visible(self._TABLE_HEADER)
        rows = Browser.get_instance().find_elements_visible(self._TABLE_ROW)
        for row in rows:
            cells = row.find_elements(*self._TABLE_CELL)
            user_data = {}
            for i, h in enumerate(headers):
                header_name = h.text.strip()
                if header_name == self._ACTION_COLUMN_NAME or not header_name:
                    continue
                key = header_name.lower().replace(" ", "_")
                user_data[key] = cells[i].text.strip()
            yield User(**user_data)

    @staticmethod
    def _get_delete_button_locator(row_index):
        index_difference = 1
        return (By.XPATH, f'//*[@id="delete-record-{row_index + index_difference}"]')

    def delete_user(self, user_to_delete):
        users = self.get_all_users()
        for index, user in enumerate(users):
            if user == user_to_delete:
                self.logger.info(f"Deleting user: {user_to_delete} at row {index + 1}")
                self._click_delete_button(index)
                return
        raise ValueError(f"User {user_to_delete} not found in the table!")

    def _click_delete_button(self, index):
        locator = self._get_delete_button_locator(index)
        delete_btn = Button(locator, f'Delete button for row {index + 1}')
        delete_btn.click()
        delete_btn.wait_for_not_displayed()
