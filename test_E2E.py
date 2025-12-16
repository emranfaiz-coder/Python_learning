import unittest

import pytest
from selenium import webdriver

from PageObjs.Login import LoginPage
from PageObjs.Shopping import ShoppingPage
from PageObjs.checkout_confirmation import Checkoutpage

@pytest.mark.usefixtures("browserinvoke")
class Test1:

    @pytest.fixture(autouse=True)
    def objectSetup(self, browserinvoke):
        self.driver = browserinvoke
        self.lp = LoginPage(self.driver)
        self.sp = ShoppingPage(self.driver)
        self.cp = Checkoutpage(self.driver)

    def test_e2e(self):
        username = "rahulshettyacademy"
        password = "learning"
        productnm = "Blackberry"
        country = "ind"

        self.lp.login(username, password)

        self.sp.shop(productnm)
        self.sp.gotocart()

        self.cp.checkoutconfirm()
        self.cp.enter_delivery_address(country)
        self.cp.validate_order()
        self.cp.getTitle()


























