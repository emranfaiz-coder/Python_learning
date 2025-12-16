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


    @pytest.mark.parametrize("test_data",[{"username" : "rahulshettyacademy", "password" : "learning",
                    "productnm" : "Blackberry", "country" : "ind"}])
    def test_e2e(self,test_data):

        self.lp.login(test_data["username"], test_data["password"])

        self.sp.shop(test_data["productnm"])
        self.sp.gotocart()

        self.cp.checkoutconfirm()
        self.cp.enter_delivery_address(test_data["country"])
        self.cp.validate_order()
        self.cp.getTitle()


























