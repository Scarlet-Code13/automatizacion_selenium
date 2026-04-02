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

# Clic en botón Edit (puede ser un link o botón)
driver.find_element(By.NAME, "btnEdit").click()

time.sleep(3)

# Editar datos
texto_largo = "titulo editada" * 10
descripcion_larga = "Descripción editada correctamente" * 10
driver.find_element(By.NAME, "title").clear()
driver.find_element(By.NAME, "title").send_keys(texto_largo)

driver.find_element(By.NAME, "description").clear()
driver.find_element(By.NAME, "description").send_keys(descripcion_larga)
time.sleep(1)
# Guardar
driver.find_element(By.NAME, "btnupdate").click()

time.sleep(3)

driver.save_screenshot("editar_nota_limite.png")
driver.quit()