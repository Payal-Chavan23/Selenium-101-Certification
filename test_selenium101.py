import os
import pytest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


URL = "https://www.testmuai.com/selenium-playground/"
GRID = "https://hub.lambdatest.com/wd/hub"


# Two different Browser/OS combinations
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
        options = webdriver
