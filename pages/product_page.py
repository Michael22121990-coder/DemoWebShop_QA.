from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class ProductPage(BasePage):
    LAPTOP_ADD_TO_CART_BTN = (
        By.XPATH,
        "//h2[@class='product-title']/a[text()='14.1-inch Laptop']/../..//input[@value='Add to cart']",
    )
    NOTIFICATION_BAR = (By.ID, "bar-notification")
    NOTIFICATION_CLOSE_BTN = (By.CSS_SELECTOR, "#bar-notification span.close")
    SHOPPING_CART_LINK = (By.CSS_SELECTOR, "a.ico-cart")

    def add_laptop_to_cart(self):
        self.click(self.LAPTOP_ADD_TO_CART_BTN)
        self.wait.until(EC.visibility_of_element_located(self.NOTIFICATION_BAR))
        self.click(self.NOTIFICATION_CLOSE_BTN)
        self.wait.until(EC.invisibility_of_element_located(self.NOTIFICATION_BAR))

    def open_cart(self):
        self.click(self.SHOPPING_CART_LINK)
