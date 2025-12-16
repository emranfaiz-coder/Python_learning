import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver=webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/angularpractice/")
driver.maximize_window()
print(driver.title)
print(driver.current_url)
driver.find_element(By.XPATH, "//input[@name='name']").send_keys("Faizan")
driver.find_element(By.NAME, "email").send_keys("ABC@gmail.com")
driver.find_element(By.ID, "exampleInputPassword1").send_keys("123456")
driver.find_element(By.ID, "exampleCheck1").click()
dropdown = Select(driver.find_element(By.ID, "exampleFormControlSelect1"))
dropdown.select_by_index(1)
time.sleep(2)
dropdown.select_by_visible_text("Male")
driver.find_element(By.CSS_SELECTOR, "input[class='btn btn-success']").click()
driver.find_element(By.XPATH, "(//input[@type='text'])[3]").click()
value=driver.find_element(By.CLASS_NAME, "alert-success").text
assert "Success" in value
print(value)
time.sleep(10)