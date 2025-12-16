import time

from selenium.webdriver.common.by import By
from PageObjs.checkout_confirmation import Checkoutpage
from Utils.utils import BrowserUtils


class ShoppingPage(BrowserUtils):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.Shoplink = (By.CSS_SELECTOR, " a[href*='shop']")
        self.products = (By.XPATH, "//div[@class='card h-100']")
        self.gotocartlink = (By.CSS_SELECTOR, "a[class*='btn-primary']")


    def shop(self,productnm):
        self.driver.find_element(*self.Shoplink).click()
        products = self.driver.find_elements(*self.products)
        for product in products:
            productName = product.find_element(By.XPATH, "div/h4/a").text
            if productName == productnm:
                product.find_element(By.XPATH, "div/button").click()

    def gotocart(self):
        self.driver.find_element(*self.gotocartlink).click()

