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

# Ir a notas
driver.find_element(By.ID, "navbarDropdownMenuLink").click()
time.sleep(1)
driver.find_element(By.XPATH, "//a[text()='All Notes']").click()

time.sleep(3)

# Eliminar hasta 3 notas correctamente
for i in range(3):
    botones = driver.find_elements(By.XPATH, "//button[text()='Delete']")
    
    if len(botones) == 0:
        print("No hay más notas para eliminar")
        break

    botones[0].click()  # siempre elimina la primera
    time.sleep(2)

driver.save_screenshot("delete_limite.png")
driver.quit()