from selenium.webdriver.common.by import By
from elements.base_element import BaseElement
from pages.base_form import BaseForm
from elements.button import Button


class AlertsForm(BaseForm):

    _ALERTS_CONTAINER = (By.XPATH, '//*[@id="javascriptAlertsWrapper"]')
    _ALERT_BUTTON_TO_SEE_ALERT = (By.XPATH, '//button[@id="alertButton"]')
    _CONFIRM_ALERT_BUTTON = (By.XPATH, '//button[@id="confirmButton"]')
    _CONFIRM_RESULT = (By.XPATH, '//*[@id="confirmResult"]')
    _PROMPT_BOX_BUTTON = (By.XPATH, '//button[@id="promtButton"]')
    _PROMPT_RESULT = (By.XPATH, '//*[@id="promptResult"]')

    def __init__(self):
        unique_element = BaseElement(self._ALERTS_CONTAINER, 'Alerts form container')
        name = 'Alerts form'
        super().__init__(unique_element, name)
        self.alert_button = Button(self._ALERT_BUTTON_TO_SEE_ALERT, 'Alert button to see alert')
        self.confirm_alert_button = Button(self._CONFIRM_ALERT_BUTTON, 'Confirm alert button')
        self.confirm_result = BaseElement(self._CONFIRM_RESULT, 'Confirm result')
        self.prompt_box_button = Button(self._PROMPT_BOX_BUTTON, 'Prompt box button')
        self.prompt_result = BaseElement(self._PROMPT_RESULT, 'Prompt Result')

    def click_alert_button_to_see_alert(self):
        self.alert_button.click()

    def click_confirm_alert_button(self):
        self.confirm_alert_button.click()

    def get_confirm_result(self):
        return self.confirm_result.get_text()

    def click_prompt_box_button(self):
        self.prompt_box_button.click()

    def get_prompt_result(self, prefix):
        text = self.prompt_result.get_text()
        return text.removeprefix(prefix).strip()
