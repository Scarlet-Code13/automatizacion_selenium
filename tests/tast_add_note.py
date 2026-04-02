from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

# Abrir la página de login
driver.get("http://localhost:3000/auth/signin")   # cambia esto por la URL de tu proyecto

driver.maximize_window()

# Esperar que cargue la página
time.sleep(2)

# Buscar los elementos del login
usuario = driver.find_element(By.NAME, "email")
contrasena = driver.find_element(By.NAME, "password")
boton_login = driver.find_element(By.NAME, "btnLogin")


usuario.send_keys("admin@localhost")
contrasena.send_keys("adminpassword")
boton_login.click()

time.sleep(3)



# Ir al menú Notes
driver.find_element(By.ID, "navbarDropdownMenuLink").click()
time.sleep(1)

# Clic en All Notes
driver.find_element(By.XPATH, "//a[text()='Add A Note']").click()

time.sleep(3)

texto_largo = "check add title" 
descripcion_larga = "check add description" 

driver.find_element(By.NAME, "title").send_keys(texto_largo)
driver.find_element(By.NAME, "description").send_keys(descripcion_larga)

time.sleep(1)

driver.find_element(By.NAME, "btnSave").click()

time.sleep(3)

driver.save_screenshot("nota_exitosamente.png")
driver.quit()