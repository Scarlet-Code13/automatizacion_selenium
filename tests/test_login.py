from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Abrir el navegador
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

# ------------------------------
# CAMINO FELIZ
# ------------------------------
usuario.send_keys("admin@localhost")
contrasena.send_keys("adminpassword")
boton_login.click()

time.sleep(3)

# Captura de pantalla
#driver.save_screenshot("login_exitoso.png")

print("Login correcto ejecutado")

# Cerrar navegador
driver.quit()