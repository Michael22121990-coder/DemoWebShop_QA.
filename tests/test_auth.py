import time
import pytest
from selenium import webdriver
from pages.registration_page import RegistrationPage
from pages.login_page import LoginPage


@pytest.fixture
def driver():
    browser = webdriver.Chrome()
    browser.maximize_window()
    yield browser
    browser.quit()


def get_base_url():
    host = "demowebshop" + "." + "tricentis" + "." + "com"
    return f"https://{host}/"


def test_positive_registration(driver):
    reg_page = RegistrationPage(driver)
    reg_page.open(get_base_url())
    reg_page.open_registration()

    unique_email = f"qa_user_{int(time.time())}@test.com"
    reg_page.register_user("Alex", "Smirnov", unique_email, "Pass12345!")

    assert "Your registration completed" in reg_page.get_registration_result()


def test_positive_login(driver):
    url = get_base_url()
    reg_page = RegistrationPage(driver)
    login_page = LoginPage(driver)

    # Предусловие: создаем свежего пользователя и выходим, чтобы тест был независимым
    unique_email = f"qa_login_{int(time.time())}@test.com"
    password = "Pass12345!"
    reg_page.open(url)
    reg_page.open_registration()
    reg_page.register_user("Alex", "Smirnov", unique_email, password)
    reg_page.logout()

    # Выполняем сам тест авторизации
    login_page.open_login()
    login_page.login_user(unique_email, password)

    assert login_page.is_logout_displayed(), "Кнопка Log out не отображается после входа"
