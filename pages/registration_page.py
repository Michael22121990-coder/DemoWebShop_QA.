from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class RegistrationPage(BasePage):
    REGISTER_LINK = (By.CSS_SELECTOR, "a.ico-register")
    GENDER_MALE_RADIO = (By.ID, "gender-male")
    FIRST_NAME_INPUT = (By.ID, "FirstName")
    LAST_NAME_INPUT = (By.ID, "LastName")
    EMAIL_INPUT = (By.ID, "Email")
    PASSWORD_INPUT = (By.ID, "Password")
    CONFIRM_PASSWORD_INPUT = (By.ID, "ConfirmPassword")
    REGISTER_BUTTON = (By.ID, "register-button")
    RESULT_MESSAGE = (By.CSS_SELECTOR, "div.result")
    LOGOUT_LINK = (By.CSS_SELECTOR, "a.ico-logout")

    def open_registration(self):
        self.click(self.REGISTER_LINK)

    def register_user(self, first_name, last_name, email, password):
        self.click(self.GENDER_MALE_RADIO)
        self.type_text(self.FIRST_NAME_INPUT, first_name)
        self.type_text(self.LAST_NAME_INPUT, last_name)
        self.type_text(self.EMAIL_INPUT, email)
        self.type_text(self.PASSWORD_INPUT, password)
        self.type_text(self.CONFIRM_PASSWORD_INPUT, password)
        self.click(self.REGISTER_BUTTON)

    def get_registration_result(self):
        return self.get_text(self.RESULT_MESSAGE)

    def logout(self):
        self.click(self.LOGOUT_LINK)
