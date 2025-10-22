from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

DEFAULT_TIMEOUT = 10

class SaucedemoLocators:
    USER = (By.ID, "user-name")
    PASS = (By.ID, "password")
    LOGIN_BTN = (By.ID, "login-button")
    INVENTORY_CONTAINER = (By.ID, "inventory_container")
    INVENTORY_TITLE = (By.CLASS_NAME, "title")
    INVENTORY_ITEMS = (By.CLASS_NAME, "inventory_item")
    MENU_BTN = (By.ID, "react-burger-menu-btn")
    FILTER = (By.CLASS_NAME, "product_sort_container")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    ADD_TO_CART_BUTTON = (By.CLASS_NAME, "btn_inventory")
    ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    ITEM_PRICE = (By.CLASS_NAME, "inventory_item_price")

def wait_for_element(driver, locator, timeout=DEFAULT_TIMEOUT):
    return WebDriverWait(driver, timeout).until(EC.presence_of_element_located(locator))

def login(driver, username="standard_user", password="secret_sauce"):
    driver.get("https://www.saucedemo.com/")
    wait_for_element(driver, SaucedemoLocators.USER).send_keys(username)
    wait_for_element(driver, SaucedemoLocators.PASS).send_keys(password)
    wait_for_element(driver, SaucedemoLocators.LOGIN_BTN).click()

def is_logged_in(driver):
    WebDriverWait(driver, DEFAULT_TIMEOUT).until(EC.url_contains("/inventory.html"))
    title_el = wait_for_element(driver, SaucedemoLocators.INVENTORY_TITLE)
    return "Products" in title_el.text or "Swag Labs" in driver.title

def get_inventory_title(driver):
    el = wait_for_element(driver, SaucedemoLocators.INVENTORY_TITLE)
    return el.text

def first_product_info(driver):
    item = wait_for_element(driver, SaucedemoLocators.INVENTORY_ITEMS)
    name = item.find_element(*SaucedemoLocators.ITEM_NAME).text
    price = item.find_element(*SaucedemoLocators.ITEM_PRICE).text
    add_btn = item.find_element(*SaucedemoLocators.ADD_TO_CART_BUTTON)
    return name, price, add_btn

def add_first_product_to_cart(driver):
    _, _, add_btn = first_product_info(driver)
    add_btn.click()

def cart_count(driver):
    try:
        el = WebDriverWait(driver, 3).until(EC.presence_of_element_located(SaucedemoLocators.CART_BADGE))
        return int(el.text)
    except Exception:
        return 0

def go_to_cart(driver):
    wait_for_element(driver, SaucedemoLocators.CART_LINK).click()
    WebDriverWait(driver, DEFAULT_TIMEOUT).until(EC.url_contains("/cart.html"))

def get_cart_items(driver):
    return driver.find_elements(*SaucedemoLocators.CART_ITEMS)
