from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

# Intentar entrar directamente a All Notes sin login
driver.get("http://localhost:3000/notes")

driver.maximize_window()
time.sleep(3)

driver.save_screenshot("ver_notas_sin_login.png")

driver.quit()