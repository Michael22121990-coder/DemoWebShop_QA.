from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    LOGIN_LINK = (By.CSS_SELECTOR, "a.ico-login")
    EMAIL_INPUT = (By.ID, "Email")
    PASSWORD_INPUT = (By.ID, "Password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "input.login-button")
    LOGOUT_LINK = (By.CSS_SELECTOR, "a.ico-logout")

    def open_login(self):
        self.click(self.LOGIN_LINK)

    def login_user(self, email, password):
        self.type_text(self.EMAIL_INPUT, email)
        self.type_text(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)

    def is_logout_displayed(self):
        return self.is_element_displayed(self.LOGOUT_LINK)
