from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

# Login
driver.get("http://localhost:3000/auth/signin")
driver.maximize_window()
time.sleep(2)

driver.find_element(By.NAME, "email").send_keys("admin@localhost")
driver.find_element(By.NAME, "password").send_keys("adminpassword")
driver.find_element(By.NAME, "btnLogin").click()

time.sleep(3)

# Ir a All Notes
driver.find_element(By.ID, "navbarDropdownMenuLink").click()
time.sleep(1)
driver.find_element(By.XPATH, "//a[text()='All Notes']").click()

time.sleep(3)

# Eliminar primera nota
driver.find_element(By.NAME, "btnDelete").click()

time.sleep(3)

driver.save_screenshot("delete_ok.png")
driver.quit()