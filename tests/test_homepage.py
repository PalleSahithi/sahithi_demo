from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
def test_login():
    options = Options()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)

    try:
        driver.get("https://www.saucedemo.com/")
        driver.find_element(By.ID, "user-name").send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()

        assert "inventory.html" in driver.current_url

    finally:
        driver.quit()


def test_invalid_login():
    options = Options()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)

    try:
        driver.get("https://www.saucedemo.com/")
        driver.find_element(By.ID, "user-name").send_keys("wrong_user")
        driver.find_element(By.ID, "password").send_keys("wrong_password")
        driver.find_element(By.ID, "login-button").click()

        error_message = driver.find_element(
            By.CSS_SELECTOR, "h3[data-test='error']"
        )

        assert error_message.is_displayed()

    finally:
        driver.quit()


def test_add_product_to_cart():
    options = Options()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)

    try:
        driver.get("https://www.saucedemo.com/")
        driver.find_element(By.ID, "user-name").send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()

        driver.find_element(
            By.ID, "add-to-cart-sauce-labs-backpack"
        ).click()

        cart_badge = driver.find_element(
            By.CLASS_NAME, "shopping_cart_badge"
        )

        assert cart_badge.text == "1"

    finally:
        driver.quit()


def test_remove_product_from_cart():
    options = Options()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)

    try:
        driver.get("https://www.saucedemo.com/")
        driver.find_element(By.ID, "user-name").send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()

        driver.find_element(
            By.ID, "add-to-cart-sauce-labs-backpack"
        ).click()

        driver.find_element(
            By.CLASS_NAME, "shopping_cart_link"
        ).click()

        driver.find_element(
            By.ID, "remove-sauce-labs-backpack"
        ).click()

        cart_badges = driver.find_elements(
            By.CLASS_NAME, "shopping_cart_badge"
        )

        assert len(cart_badges) == 0

    finally:
        driver.quit()


def test_product_sorting():
    options = Options()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)

    try:
        driver.get("https://www.saucedemo.com/")
        driver.find_element(By.ID, "user-name").send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()

        sort_dropdown = driver.find_element(
            By.CLASS_NAME, "product_sort_container"
        )

        select = Select(sort_dropdown)
        select.select_by_value("lohi")

        prices = driver.find_elements(
            By.CLASS_NAME, "inventory_item_price"
        )

        price_values = [
            float(price.text.replace("$", ""))
            for price in prices
        ]

        assert price_values == sorted(price_values)

    finally:
        driver.quit()


def test_product_details():
    options = Options()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)

    try:
        driver.get("https://www.saucedemo.com/")
        driver.find_element(By.ID, "user-name").send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()

        driver.find_element(By.ID, "item_4_title_link").click()

        assert "inventory-item.html?id=4" in driver.current_url

        product_name = driver.find_element(
            By.CLASS_NAME, "inventory_details_name"
        )

        assert product_name.text == "Sauce Labs Backpack"

    finally:
        driver.quit()


def test_checkout_required_fields():
    options = Options()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)

    try:
        driver.get("https://www.saucedemo.com/")
        driver.find_element(By.ID, "user-name").send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()

        driver.find_element(
            By.ID, "add-to-cart-sauce-labs-backpack"
        ).click()

        driver.find_element(
            By.CLASS_NAME, "shopping_cart_link"
        ).click()

        driver.find_element(By.ID, "checkout").click()
        driver.find_element(By.ID, "continue").click()

        error_message = driver.find_element(
            By.CSS_SELECTOR, "h3[data-test='error']"
        )

        assert error_message.is_displayed()

    finally:
        driver.quit()


def test_valid_checkout_information():
    options = Options()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)

    try:
        driver.get("https://www.saucedemo.com/")

        driver.find_element(By.ID, "user-name").send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()

        driver.find_element(
            By.ID, "add-to-cart-sauce-labs-backpack"
        ).click()

        driver.find_element(
            By.CLASS_NAME, "shopping_cart_link"
        ).click()

        driver.find_element(By.ID, "checkout").click()

        driver.find_element(By.ID, "first-name").send_keys("Sahithi")
        driver.find_element(By.ID, "last-name").send_keys("Reddy")
        driver.find_element(By.ID, "postal-code").send_keys("500001")

        driver.find_element(By.ID, "continue").click()

        assert "checkout-step-two.html" in driver.current_url

        page_title = driver.find_element(By.CLASS_NAME, "title")

        assert page_title.text == "Checkout: Overview"

    finally:
        driver.quit()


def test_complete_purchase():
    options = Options()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)

    try:
        driver.get("https://www.saucedemo.com/")

        driver.find_element(By.ID, "user-name").send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()

        driver.find_element(
            By.ID, "add-to-cart-sauce-labs-backpack"
        ).click()

        driver.find_element(
            By.CLASS_NAME, "shopping_cart_link"
        ).click()

        driver.find_element(By.ID, "checkout").click()

        driver.find_element(By.ID, "first-name").send_keys("Sahithi")
        driver.find_element(By.ID, "last-name").send_keys("Reddy")
        driver.find_element(By.ID, "postal-code").send_keys("500001")

        driver.find_element(By.ID, "continue").click()

        driver.find_element(By.ID, "finish").click()

        assert "checkout-complete.html" in driver.current_url

        confirmation_message = driver.find_element(
            By.CLASS_NAME, "complete-header"
        )

        assert confirmation_message.text == "Thank you for your order!"

    finally:
        driver.quit()
def test_logout():
    options = Options()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)

    try:
        driver.get("https://www.saucedemo.com/")

        driver.find_element(By.ID, "user-name").send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()

        driver.find_element(By.ID, "react-burger-menu-btn").click()

        logout = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.ID, "logout_sidebar_link"))
        )
        driver.execute_script("arguments[0].click();", logout)

        assert driver.current_url == "https://www.saucedemo.com/"

    finally:
        driver.quit()