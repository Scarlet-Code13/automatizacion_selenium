from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("http://localhost:3000/auth/signin")

time.sleep(2)

driver.find_element(By.NAME, "email").send_keys("usuario_incorrecto@gmail.com")
driver.find_element(By.NAME, "password").send_keys("123")
driver.find_element(By.NAME, "btnLogin").click()

time.sleep(3)

driver.save_screenshot("login_negativo.png")
driver.quit()