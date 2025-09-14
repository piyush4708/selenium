import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service

# object = Service()
driver = webdriver.Chrome()
driver.get("http://127.0.0.1:8000/")
driver.maximize_window()
driver.find_element(By.NAME, "username").send_keys("piyush")
# driver.find_element(By.XPATH, "//input[@name='email']").send_keys("piyush@gmail.com")
driver.find_element(By.CSS_SELECTOR, "input[name='email']").send_keys("piyush!@56.com")
driver.find_element(By.)
print(driver.title)

driver.implicitly_wait(10)

driver.quit()