from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):
    PRODUCT_NAME_LINK = (By.CSS_SELECTOR, "td.product a.product-name")
    REMOVE_CHECKBOX = (By.NAME, "removefromcart")
    UPDATE_CART_BUTTON = (By.NAME, "updatecart")
    EMPTY_CART_MESSAGE = (By.CSS_SELECTOR, "div.order-summary-content")

    def get_cart_product_names(self):
        elements = self.driver.find_elements(*self.PRODUCT_NAME_LINK)
        return [el.text for el in elements]

    def is_product_in_cart(self, product_name):
        return product_name in self.get_cart_product_names()

    def remove_all_products(self):
        checkboxes = self.driver.find_elements(*self.REMOVE_CHECKBOX)
        for checkbox in checkboxes:
            if not checkbox.is_selected():
                checkbox.click()
        self.click(self.UPDATE_CART_BUTTON)

    def get_empty_cart_text(self):
        return self.get_text(self.EMPTY_CART_MESSAGE)
