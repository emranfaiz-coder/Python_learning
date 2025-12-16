import time

from selenium.webdriver.common.by import By

from PageObjs.Shopping import ShoppingPage
from Utils.utils import BrowserUtils


class LoginPage(BrowserUtils):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.Username = (By.ID, "username")
        self.Password = (By.NAME, "password")
        self.terms = (By.NAME, "terms")
        self.signinbutton = (By.ID, "signInBtn")

    def login(self, username, password):
        self.driver.find_element(*self.Username).send_keys(username)
        self.driver.find_element(*self.Password).send_keys(password)
        self.driver.find_element(*self.terms).click()
        self.driver.find_element(*self.signinbutton).click()
        time.sleep(5)

