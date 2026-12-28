import os
import pytest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


URL = "https://www.testmuai.com/selenium-playground/"
GRID = "https://hub.lambdatest.com/wd/hub"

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

    browser_driver = webdriver.Remote(
        command_executor=GRID,
        options=options
    )

    browser_driver.maximize_window()

    yield browser_driver

    browser_driver.quit()


# TEST SCENARIO 1 - SIMPLE FORM DEMO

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

    wait.until(
        EC.visibility_of_element_located(
            (By.ID, "user-message")
        )
    ).send_keys(message)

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


# TEST SCENARIO 2 - DRAG AND DROP SLIDER

def test_slider(driver):
    driver.get(URL)
    wait = WebDriverWait(driver, 20)

    wait.until(
        EC.element_to_be_clickable(
    
