import pytest
from selenium import webdriver
from pages.product_page import ProductPage
from pages.cart_page import CartPage


@pytest.fixture
def driver():
    browser = webdriver.Chrome()
    browser.maximize_window()
    yield browser
    browser.quit()


def get_base_url():
    host = "demowebshop" + "." + "tricentis" + "." + "com"
    return f"https://{host}/"


def test_add_product_to_cart(driver):
    product_page = ProductPage(driver)
    cart_page = CartPage(driver)

    product_page.open(get_base_url())
    product_page.add_laptop_to_cart()
    product_page.open_cart()

    assert cart_page.is_product_in_cart("14.1-inch Laptop"), "Добавленный товар не найден в корзине"


def test_remove_product_from_cart(driver):
    product_page = ProductPage(driver)
    cart_page = CartPage(driver)

    # Предусловие: сначала добавляем товар в корзину, чтобы тест не зависел от других тестов
    product_page.open(get_base_url())
    product_page.add_laptop_to_cart()
    product_page.open_cart()
    assert cart_page.is_product_in_cart("14.1-inch Laptop")

    # Удаляем товар и проверяем, что его больше нет
    cart_page.remove_all_products()

    assert not cart_page.is_product_in_cart("14.1-inch Laptop"), "Товар остался в корзине после удаления"
    assert "Your Shopping Cart is empty!" in cart_page.get_empty_cart_text()
