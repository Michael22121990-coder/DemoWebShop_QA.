import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

@pytest.fixture
def driver():
    browser = webdriver.Chrome()
    browser.maximize_window()
    browser.implicitly_wait(10)
    host = "demowebshop" + "." + "tricentis" + "." + "com"
    browser.get(f"https://{host}/")
    yield browser
    browser.quit()

def test_task1_tag_and_css(driver):
    # 10 элементов по TAG_NAME
    driver.find_element(By.TAG_NAME, "body")
    driver.find_element(By.TAG_NAME, "div")
    driver.find_element(By.TAG_NAME, "span")
    driver.find_element(By.TAG_NAME, "form")
    driver.find_element(By.TAG_NAME, "input")
    driver.find_element(By.TAG_NAME, "ul")
    driver.find_element(By.TAG_NAME, "li")
    driver.find_element(By.TAG_NAME, "a")
    driver.find_element(By.TAG_NAME, "img")
    driver.find_element(By.TAG_NAME, "strong")

    # 10 элементов по CSS_SELECTOR
    driver.find_element(By.CSS_SELECTOR, ".header-logo")
    driver.find_element(By.CSS_SELECTOR, "a.ico-register")
    driver.find_element(By.CSS_SELECTOR, "a.ico-login")
    driver.find_element(By.CSS_SELECTOR, "#topcartlink")
    driver.find_element(By.CSS_SELECTOR, ".ico-wishlist")
    driver.find_element(By.CSS_SELECTOR, "#small-searchterms")
    driver.find_element(By.CSS_SELECTOR, "input.search-box-button")
    driver.find_element(By.CSS_SELECTOR, ".top-menu")
    driver.find_element(By.CSS_SELECTOR, "#newsletter-email")
    driver.find_element(By.CSS_SELECTOR, "#vote-poll-1")

def test_task2_other_strategies_and_xpath(driver):
    # По CLASS_NAME, ID, NAME
    driver.find_element(By.CLASS_NAME, "header-links")
    driver.find_element(By.CLASS_NAME, "footer-menu-wrapper")
    driver.find_element(By.ID, "dialog-notifications-success")
    driver.find_element(By.ID, "bar-notification")
    driver.find_element(By.ID, "newsletter-subscribe-button")
    driver.find_element(By.NAME, "q")
    driver.find_element(By.NAME, "NewsletterEmail")
    driver.find_element(By.NAME, "pollanswers-1")

    # По атрибутам и XPATH
    driver.find_element(By.CSS_SELECTOR, "[href='/register']")
    driver.find_element(By.CSS_SELECTOR, "[type='submit']")
    driver.find_element(By.XPATH, "//a[@class='ico-login']")
    driver.find_element(By.XPATH, "//input[@id='small-searchterms']")
    driver.find_element(By.XPATH, "//div[@class='header-logo']//img")
    driver.find_element(By.XPATH, "//ul[@class='top-menu']//a[contains(text(),'Books')]")
    driver.find_element(By.XPATH, "//strong[text()='Categories']")
    driver.find_element(By.XPATH, "//strong[text()='Manufacturers']")
    driver.find_element(By.XPATH, "//input[@id='vote-poll-1']")
    driver.find_element(By.XPATH, "//div[@class='footer-poweredby']")
