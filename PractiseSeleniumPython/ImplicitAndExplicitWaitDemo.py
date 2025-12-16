import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

Expectedname = ["Cauliflower - 1 Kg", "Cucumber - 1 Kg", "Raspberry - 1/4 Kg", "Strawberry - 1/4 Kg", "Water Melon - 1 Kg"]
Actulaname = []
driver=webdriver.Chrome()
driver.implicitly_wait(3)
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")
driver.maximize_window()
driver.find_element(By.XPATH, "//input[@class='search-keyword']").send_keys("er")
time.sleep(2)
products = driver.find_elements(By.XPATH, "//div[@class='products']/div")
count=len(products)
print(count)
assert count > 0
for product in products:
    Actulaname.append(product.find_element(By.XPATH, "h4").text)
    product.find_element(By.XPATH, "div/button").click()
print(Actulaname)
assert Expectedname == Actulaname
time.sleep(2)
driver.find_element(By.XPATH, "//img[@alt='Cart']").click()
driver.find_element(By.XPATH, "//button[text()='PROCEED TO CHECKOUT']").click()
#sum validation

Amounts = driver.find_elements(By.CSS_SELECTOR, "tr td:nth-child(5) p")
sum=0
for Amount in Amounts:
    sum=sum + int(Amount.text)

print(sum)
totalamt = int(driver.find_element(By.CSS_SELECTOR, ".totAmt").text)
print(totalamt)
assert sum == totalamt

driver.find_element(By.CSS_SELECTOR, ".promoCode").send_keys("rahulshettyacademy")
driver.find_element(By.CLASS_NAME, "promoBtn").click()
wait = WebDriverWait(driver, 10)
wait.until(expected_conditions.presence_of_element_located((By.CLASS_NAME, "promoInfo")))
codeApplied=driver.find_element(By.CLASS_NAME, "promoInfo").text
print(codeApplied)
discount = float(driver.find_element(By.CSS_SELECTOR, ".discountAmt").text)
print(discount)
assert totalamt > discount


