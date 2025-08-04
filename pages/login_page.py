
from selenium.webdriver.common.by import By
from .base_page import BasePage

class LoginPage(BasePage):
    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    LOGIN_BTN = (By.ID, "submit")  # Adjust selector as per actual webpage
    ERROR_MSG = (By.ID, "error")

    def open(self, url):
        self.driver.get(url)

    def login(self, username, password):
        self.find(self.USERNAME).send_keys(username)
        self.find(self.PASSWORD).send_keys(password)
        self.find(self.LOGIN_BTN).click()

    def get_error(self):
        return self.find(self.ERROR_MSG).text
