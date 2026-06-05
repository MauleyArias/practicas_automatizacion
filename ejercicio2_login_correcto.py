import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.firefox import GeckoDriverManager

# Configuracion del driver
driver = webdriver.Firefox(service=Service(GeckoDriverManager().install()))
driver.maximize_window()
wait = WebDriverWait(driver, 10)

try:
    # 1. Abrir SauceDemo
    driver.get("https://www.saucedemo.com")
    time.sleep(1)

    # ASSERT 1: Verificar titulo de la pagina (localizador: Title)
    assert "Swag Labs" in driver.title, "ERROR: El titulo de la pagina no es correcto"
    print("ASSERT 1 OK - Titulo correcto:", driver.title)

    # 2. Ingresar usuario (localizador: ID)
    driver.find_element(By.ID, "user-name").send_keys("standard_user")

    # 3. Ingresar contrasena (localizador: ID)
    driver.find_element(By.ID, "password").send_keys("secret_sauce")

    # 4. Click en boton Login (localizador: ID)
    driver.find_element(By.ID, "login-button").click()
    time.sleep(2)

    # 5. Esperar que cargue la pagina de productos
    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".inventory_list")))

    # ASSERT 2: Verificar que se muestra la pagina de productos (localizador: CSS Selector)
    titulo = driver.find_element(By.CSS_SELECTOR, ".title").text
    assert titulo == "Products", f"ERROR: Se esperaba 'Products' pero se obtuvo '{titulo}'"
    print("ASSERT 2 OK - Pagina de productos visible:", titulo)

    # ASSERT 3: Verificar que el boton logout existe (localizador: XPath)
    menu_btn = driver.find_element(By.XPATH, "//button[@id='react-burger-menu-btn']")
    assert menu_btn.is_displayed(), "ERROR: El menu de usuario no esta visible"
    print("ASSERT 3 OK - Usuario logueado correctamente, menu visible")

    # Captura de pantalla
    driver.save_screenshot("screenshots/ejercicio2_login_correcto.png")
    print("Captura guardada: screenshots/ejercicio2_login_correcto.png")

    print("\n✓ Ejercicio 2 - Login Correcto: EXITOSO")

except AssertionError as e:
    print(f"\n✗ FALLO: {e}")
    driver.save_screenshot("screenshots/ejercicio2_error.png")

finally:
    time.sleep(2)
    driver.quit()

    