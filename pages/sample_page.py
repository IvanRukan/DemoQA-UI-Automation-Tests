from selenium.webdriver.common.by import By
from pages.base_form import BaseForm
from elements.base_element import BaseElement


class SamplePage(BaseForm):

    _SAMPLE_PAGE_HEADING = (By.XPATH, '//*[@id="sampleHeading"]')

    def __init__(self):
        unique_element = BaseElement(self._SAMPLE_PAGE_HEADING, 'Sample page heading')
        name = 'Sample page'
        super().__init__(unique_element, name)
