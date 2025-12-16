import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
name='Faizan'
name2='RAMSHA'
name3='SHAYAN'
driver=webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()
driver.find_element(By.CSS_SELECTOR, "input[class='inputs']").send_keys(name)
driver.find_element(By.ID, "alertbtn").click()
alerts = driver.switch_to.alert
alerttxt = alerts.text
print (alerttxt)
assert name in alerttxt
time.sleep(3)
alerts.accept()
time.sleep(1)

driver.find_element(By.CSS_SELECTOR, "input[class='inputs']").send_keys(name2)
driver.find_element(By.ID, "confirmbtn").click()
alerts2 = driver.switch_to.alert
alerttxt2 = alerts2.text
print (alerttxt2)
assert name2 in alerttxt2
time.sleep(3)
alerts2.accept()
time.sleep(2)


driver.find_element(By.CSS_SELECTOR, "input[class='inputs']").send_keys(name3)
driver.find_element(By.ID, "confirmbtn").click()
alerts2 = driver.switch_to.alert
alerttxt2 = alerts2.text
print (alerttxt2)
assert name3 in alerttxt2
time.sleep(3)
alerts2.dismiss()
time.sleep(2)


