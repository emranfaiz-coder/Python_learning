from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from Utils.utils import BrowserUtils


class Checkoutpage(BrowserUtils):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.checkoutbutton = (By.XPATH, "//button[@class='btn btn-success']")
        self.countryinput = (By.ID, "country")
        self.countryoption = (By.LINK_TEXT, "India")
        self.checkbox = (By.XPATH, "//div[@class='checkbox checkbox-primary']")
        self.submit = (By.CSS_SELECTOR, "[type='submit']")
        self.successmsg = (By.CLASS_NAME, "alert-success")

    def checkoutconfirm(self):
        self.driver.find_element(*self.checkoutbutton).click()

    def enter_delivery_address(self, countryName):
        self.driver.find_element(*self.countryinput).send_keys(countryName)
        wait = WebDriverWait(self.driver, 10)
        wait.until(expected_conditions.presence_of_element_located((self.countryinput)))
        self.driver.find_element(*self.countryinput).click()
        self.driver.find_element(*self.checkbox).click()
        self.driver.find_element(*self.submit).click()

    def validate_order(self):
        successText = self.driver.find_element(*self.successmsg).text
        assert "Success! Thank you!" in successText

    def getTitle(self):
        return self.driver.title