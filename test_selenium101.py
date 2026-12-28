import os
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC

URL = "https://www.testmuai.com/selenium-playground/"
GRID = "https://hub.lambdatest.com/wd/hub"


@pytest.fixture(params=[
    ("chrome", "Windows 10"),
    ("firefox", "macOS Ventura")
])
def driver(request):
    browser, operating_system = request.param

    if browser == "chrome":
        options = webdriver.ChromeOptions()
    else:
        options = webdriver.FirefoxOptions()

    options.set_capability("LT:Options", {
        "username": os.environ["LT_USERNAME"],
        "accessKey": os.environ["LT_ACCESS_KEY"],
        "platformName": operating_system,
        "build": "Selenium 101 Certification",
        "name": request.node.name,
        "video": True,
        "visual": True,
        "network": True,
        "console": True
    })

    driver = webdriver.Remote(
        command_executor=GRID,
        options=options
    )

    driver.maximize_window()
    yield driver
    driver.quit()


def test_simple_form(driver):
    driver.get(URL)
    wait = WebDriverWait(driver, 20)

    wait.until(EC.element_to_be_clickable(
        (By.LINK_TEXT, "Simple Form Demo")
    )).click()

    assert "simple-form-demo" in driver.current_url

    message = "Welcome to TestMu AI"

    driver.find_element(
        By.ID, "user-message"
    ).send_keys(message)

    driver.find_element(
        By.ID, "showInput"
    ).click()

    actual = driver.find_element(
        By.ID, "message"
    ).text

    assert actual == message


import os
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC

URL = "https://www.testmuai.com/selenium-playground/"
GRID = "https://hub.lambdatest.com/wd/hub"


@pytest.fixture(params=[
    ("chrome", "Windows 10"),
    ("firefox", "macOS Ventura")
])
def driver(request):
    browser, operating_system = request.param

    if browser == "chrome":
        options = webdriver.ChromeOptions()
    else:
        options = webdriver.FirefoxOptions()

    options.set_capability("LT:Options", {
        "username": os.environ["LT_USERNAME"],
        "accessKey": os.environ["LT_ACCESS_KEY"],
        "platformName": operating_system,
        "build": "Selenium 101 Certification",
        "name": request.node.name,
        "video": True,
        "visual": True,
        "network": True,
        "console": True
    })

    driver = webdriver.Remote(
        command_executor=GRID,
        options=options
    )

    driver.maximize_window()
    yield driver
    driver.quit()


def test_simple_form(driver):
    driver.get(URL)
    wait = WebDriverWait(driver, 20)

    wait.until(EC.element_to_be_clickable(
        (By.LINK_TEXT, "Simple Form Demo")
    )).click()

    assert "simple-form-demo" in driver.current_url

    message = "Welcome to TestMu AI"

    driver.find_element(
        By.ID, "user-message"
    ).send_keys(message)

    driver.find_element(
        By.ID, "showInput"
    ).click()

    actual = driver.find_element(
        By.ID, "message"
    ).text

    assert actual == message


def test_slider(driver):
    driver.get(URL)
    wait = WebDriverWait(driver, 20)

    wait.until(EC.element_to_be_clickable(
        (By.LINK_TEXT, "Drag & Drop Sliders")
    )).click()

    slider = wait.until(
        EC.presence_of_element_located(
            (By.CSS_SELECTOR, "#slider3 input")
        )
    )

    slider.send_keys(Keys.HOME)

for _ in range(95):
    slider.send_keys(Keys.ARROW_RIGHT)

    output = driver.find_element(
        By.ID, "rangeSuccess"
    ).text

    assert output == "95"


def test_input_form(driver):
    driver.get(URL)
    wait = WebDriverWait(driver, 20)

    wait.until(EC.element_to_be_clickable(
        (By.LINK_TEXT, "Input Form Submit")
    )).click()

    submit = driver.find_element(
        By.CSS_SELECTOR, "button[type='submit']"
    )

    submit.click()

    name = driver.find_element(By.NAME, "name")

    error = driver.execute_script(
        "return arguments[0].validationMessage;",
        name
    )

    assert error in [
    "Please fill in this field.",
    "Please fill out this field."
]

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

    Select(driver.find_element(
        By.NAME, "country"
    )).select_by_visible_text("United States")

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

    submit.click()

    success = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, ".success-msg")
        )
    ).text

    assert (
        "Thanks for contacting us, we will get back to you shortly."
        in success
    )



def test_input_form(driver):
    driver.get(URL)
    wait = WebDriverWait(driver, 20)

    wait.until(EC.element_to_be_clickable(
        (By.LINK_TEXT, "Input Form Submit")
    )).click()

    submit = driver.find_element(
        By.CSS_SELECTOR, "button[type='submit']"
    )

    submit.click()

    name = driver.find_element(By.NAME, "name")

    error = driver.execute_script(
        "return arguments[0].validationMessage;",
        name
    )

    assert error in [
    "Please fill in this field.",
    "Please fill out this field."
]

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

    Select(driver.find_element(
        By.NAME, "country"
    )).select_by_visible_text("United States")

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

    submit.click()

    success = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, ".success-msg")
        )
    ).text

    assert (
        "Thanks for contacting us, we will get back to you shortly."
        in success
    )
