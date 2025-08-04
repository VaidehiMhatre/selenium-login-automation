import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pytest
from selenium import webdriver
import chromedriver_autoinstaller
from pages.login_page import LoginPage

@pytest.fixture
def driver():
    chromedriver_autoinstaller.install()
    driver = webdriver.Chrome()
    yield driver
    driver.quit()

def test_valid_login(driver):
    login = LoginPage(driver)
    login.open("https://practicetestautomation.com/practice-test-login/")
    login.login("student", "Password123")
    assert "Logged In Successfully" in driver.page_source

def test_invalid_login(driver):
    login = LoginPage(driver)
    login.open("https://practicetestautomation.com/practice-test-login/")
    login.login("student", "wrongpassword")
    assert "Your password is invalid!" in login.get_error()
