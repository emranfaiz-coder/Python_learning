import time
from selenium import webdriver
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait

driver=webdriver.Chrome()
driver.implicitly_wait(3)
driver.get("https://rahulshettyacademy.com/loginpagePractise/")
time.sleep(3)
driver.find_element(By.CSS_SELECTOR, ".blinkingText").click()
time.sleep(3)
WindowsOpened = driver.window_handles
driver.switch_to.window(WindowsOpened[1])
emailid = driver.find_element(By.LINK_TEXT, "mentor@rahulshettyacademy.com").text
time.sleep(3)
driver.close()
driver.switch_to.window(WindowsOpened[0])
driver.find_element(By.NAME, "username").send_keys(emailid)
driver.find_element(By.NAME, "password").send_keys("123455")
driver.find_element(By.ID, "terms").click()
driver.find_element(By.ID, "signInBtn").click()
time.sleep(3)
wait = WebDriverWait(driver,10)
wait.until(expected_conditions.visibility_of_element_located((By.CSS_SELECTOR, ".alert-danger")))
print(driver.find_element(By.CSS_SELECTOR, ".alert-danger").text)
