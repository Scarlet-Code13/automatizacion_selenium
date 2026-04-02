from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

# Abrir el login
driver.get("http://localhost:3000/auth/signin")
driver.maximize_window()
time.sleep(2)

# Iniciar sesión
driver.find_element(By.NAME, "email").send_keys("admin@localhost")
driver.find_element(By.NAME, "password").send_keys("adminpassword")
driver.find_element(By.NAME, "btnLogin").click()

time.sleep(3)

# Abrir el menú Notes
driver.find_element(By.ID, "navbarDropdownMenuLink").click()
time.sleep(1)

# Clic en All Notes
driver.find_element(By.XPATH, "//a[text()='All Notes']").click()

time.sleep(3)

# Verificar que existe al menos una nota
notas = driver.find_elements(By.CLASS_NAME, "card")

if len(notas) > 0:
    print("Notas visibles correctamente")
else:
    print("No hay notas")

# Captura de pantalla
driver.save_screenshot("visualizar_notas.png")

driver.quit()