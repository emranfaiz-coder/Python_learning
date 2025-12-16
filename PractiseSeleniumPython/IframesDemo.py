import time
from selenium import webdriver
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
chromeoptions = webdriver.ChromeOptions()
chromeoptions.add_argument('headless') #to run without opening browser
chromeoptions.add_argument("--ignore-certificate-errors") # to ignore security page before login page
driver = webdriver.Chrome(options=chromeoptions)
driver=webdriver.Chrome(options=chromeoptions)
driver.implicitly_wait(3)
driver.maximize_window()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.execute_script("window.scrollBy(0,1250);")
driver.switch_to.frame("courses-iframe")
time.sleep(3)
driver.find_element(By.LINK_TEXT, "JOIN NOW").click()
print(driver.find_element(By.LINK_TEXT, "JOIN NOW").text)
driver.switch_to.default_content()
windowsOpened = driver.window_handles
driver.switch_to.window(windowsOpened[1])
driver.find_element(By.ID, "name").send_keys("Faizan")
driver.find_element(By.ID, "email").send_keys("Faizan@12345.com")
driver.find_element(By.ID, "allowMarketingEmails").click()
driver.get_screenshot_as_file("screenshot.png")
time.sleep(3)