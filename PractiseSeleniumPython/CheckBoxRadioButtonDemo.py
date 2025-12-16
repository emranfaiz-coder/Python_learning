import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver=webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()
checkboxes = driver.find_elements(By.XPATH, "//input[@type='checkbox']")
print (len(checkboxes))
for checkbox in checkboxes:
    if checkbox.get_attribute("value") == "option3":
        checkbox.click()
        assert checkbox.is_selected() == True
        print (checkbox.is_selected())
        break
RadioButtons = driver.find_elements(By.XPATH, "//input[@type='radio']")
print (len(RadioButtons))
for RadioButton in RadioButtons:
    if RadioButton.get_attribute("value") == "radio2":
        RadioButton.click()
        assert RadioButton.is_selected() == True
        print (RadioButton.is_selected())
        break

assert driver.find_element(By.ID, "displayed-text").is_displayed()
print (driver.find_element(By.ID, "displayed-text").is_displayed())
driver.find_element(By.ID, "hide-textbox").click()
assert not driver.find_element(By.ID, "displayed-text").is_displayed()
print (driver.find_element(By.ID, "displayed-text").is_displayed())
time.sleep(3)