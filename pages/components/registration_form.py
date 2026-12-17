from selenium.webdriver.common.by import By
from elements.button import Button
from elements.input import Input
from pages.base_form import BaseForm


class RegistrationForm(BaseForm):

    _SUBMIT_BUTTON = (By.XPATH, '//*[@id="submit"]')
    _FIRST_NAME_INPUT = (By.XPATH, '//input[@id="firstName"]')
    _LAST_NAME_INPUT = (By.XPATH, '//input[@id="lastName"]')
    _USER_EMAIL_INPUT = (By.XPATH, '//input[@id="userEmail"]')
    _AGE_INPUT = (By.XPATH, '//input[@id="age"]')
    _SALARY_INPUT = (By.XPATH, '//input[@id="salary"]')
    _DEPARTMENT_INPUT = (By.XPATH, '//input[@id="department"]')

    def __init__(self):
        unique_element = Button(self._SUBMIT_BUTTON, 'Submit Button')
        name = 'Registration Form'
        super().__init__(unique_element, name)
        self.first_name = Input(self._FIRST_NAME_INPUT, 'First name input')
        self.last_name = Input(self._LAST_NAME_INPUT, 'Last name input')
        self.user_email = Input(self._USER_EMAIL_INPUT, 'Email input')
        self.age = Input(self._AGE_INPUT, 'Age input')
        self.salary = Input(self._SALARY_INPUT, 'Salary input')
        self.department = Input(self._DEPARTMENT_INPUT, 'Department input')

    def fill__form(self, user):
        self.first_name.type(user.first_name)
        self.last_name.type(user.last_name)
        self.user_email.type(user.email)
        self.age.type(user.age)
        self.salary.type(user.salary)
        self.department.type(user.department)

    def submit_form(self):
        self.unique_element.click()
