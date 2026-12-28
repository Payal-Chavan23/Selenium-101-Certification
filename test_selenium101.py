import os
import pytest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains


URL = "https://www.testmuai.com/selenium-playground/"
GRID = "https://hub.lambdatest.com/wd/hub"


# Browser and OS configurations
BROWSERS = [
    ("chrome", "Windows 10"),
    ("firefox", "macOS Ventura")
]


@pytest.fixture(params=BROWSERS)
def driver(request):

    browser, operating_system = request.param

    if browser == "chrome":
        options = webdriver.ChromeOptions()
    else:
        options = webdriver.FirefoxOptions()

    options.set_capability(
        "LT:Options",
        {
            "username": os.environ["LT_USERNAME"],
            "accessKey": os.environ["LT_ACCESS_KEY"],
            "platformName": operating_system,
            "build": "Selenium 101 Certification",
            "name": request.node.name,
            "video": True,
            "visual": True,
            "network": True,
            "console": True
        }
    )

    browser_driver = webdriver.Remote(
        command_executor=GRID,
        options=options
    )

    browser_driver.maximize_window()

    yield browser_driver

    browser_driver.quit()


# ==========================================
# TEST SCENARIO 1 - SIMPLE FORM DEMO
# ==========================================

def test_simple_form(driver):

    driver.get(URL)

    wait = WebDriverWait(driver, 20)

    wait.until(
        EC.element_to_be_clickable(
            (By.LINK_TEXT, "Simple Form Demo")
        )
    ).click()

    assert "simple-form-demo" in driver.current_url

    message = "Welcome to TestMu AI"

    message_box = wait.until(
        EC.visibility_of_element_located(
            (By.ID, "user-message")
        )
    )

    message_box.send_keys(message)

    wait.until(
        EC.element_to_be_clickable(
            (By.ID, "showInput")
        )
    ).click()

    actual_message = wait.until(
        EC.visibility_of_element_located(
            (By.ID, "message")
        )
    ).text

    assert actual_message == message


# ==========================================
# TEST SCENARIO 2 - DRAG AND DROP SLIDER
# ==========================================

def test_slider(driver):

    driver.get(URL)

    wait = WebDriverWait(driver, 20)

    wait.until(
        EC.element_to_be_clickable(
            (By.LINK_TEXT, "Drag & Drop Sliders")
        )
    ).click()

    slider = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "#slider3 input")
        )
    )

    # Set slider to minimum value
    slider.send_keys(Keys.HOME)

    # Move slider towards 95
    for _ in range(95):
        slider.send_keys(Keys.ARROW_RIGHT)

    output = wait.until(
        EC.visibility_of_element_located(
            (By.ID, "rangeSuccess")
        )
    ).text

    assert output == "95", (
        f"Expected slider value 95, but got {output}"
    )


# ==========================================
# TEST SCENARIO 3 - INPUT FORM SUBMIT
# ==========================================

def test_input_form(driver):

    driver.get(URL)

    wait = WebDriverWait(driver, 20)

    wait.until(
        EC.element_to_be_clickable(
            (By.LINK_TEXT, "Input Form Submit")
        )
    ).click()

    submit = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "button[type='submit']")
        )
    )

    # Submit empty form
    submit.click()

    name_field = driver.find_element(
        By.NAME, "name"
    )

    error_message = driver.execute_script(
        "return arguments[0].validationMessage;",
        name_field
    )

    assert error_message in [
        "Please fill in this field.",
        "Please fill out this field."
    ]

    # Fill form details

    driver.find_element(
        By.NAME, "name"
    ).send_keys("Payal Chavan")

    driver.find_element(
        By.ID, "inputEmail4"
    ).send_keys("payal@example.com")

    driver.find_element(
        By.NAME, "password"
    ).send_keys("Test@12345")

    driver.find_element(
        By.NAME, "company"
    ).send_keys("Test Company")

    driver.find_element(
        By.NAME, "website"
    ).send_keys("https://example.com")

    Select(
        driver.find_element(
            By.NAME, "country"
        )
    ).select_by_visible_text("United States")

    driver.find_element(
        By.NAME, "city"
    ).send_keys("New York")

    driver.find_element(
        By.NAME, "address_line1"
    ).send_keys("123 Main Street")

    driver.find_element(
        By.NAME, "address_line2"
    ).send_keys("Apartment 5")

    driver.find_element(
        By.ID, "inputState"
    ).send_keys("New York")

    driver.find_element(
        By.NAME, "zip"
    ).send_keys("10001")

    # Submit completed form
    submit.click()

    success_message = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, ".success-msg")
        )
    ).text

    assert (
        "Thanks for contacting us, we will get back to you shortly."
        in success_message
    )
