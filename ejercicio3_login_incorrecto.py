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

    # 2. Ingresar usuario INVALIDO (localizador: ID)
    driver.find_element(By.ID, "user-name").send_keys("usuario_invalido")

    # 3. Ingresar contrasena INCORRECTA (localizador: Name)
    driver.find_element(By.NAME, "password").send_keys("contrasena_incorrecta")

    # 4. Click en boton Login (localizador: CSS Selector)
    driver.find_element(By.CSS_SELECTOR, "#login-button").click()
    time.sleep(2)

    # 5. Esperar mensaje de error
    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".error-message-container")))

    # ASSERT 2: Verificar que aparece el contenedor de error (localizador: CSS Selector)
    error_container = driver.find_element(By.CSS_SELECTOR, ".error-message-container")
    assert error_container.is_displayed(), "ERROR: El mensaje de error no es visible"
    print("ASSERT 2 OK - Contenedor de error visible")

    # ASSERT 3: Verificar texto exacto del mensaje de error (localizador: XPath)
    mensaje_error = driver.find_element(By.XPATH, "//h3[@data-test='error']").text
    expected = "Epic sadface: Username and password do not match any user in this service"
    assert mensaje_error == expected, f"ERROR: Mensaje incorrecto: '{mensaje_error}'"
    print("ASSERT 3 OK - Mensaje de error correcto:", mensaje_error)

    # ASSERT 4: Verificar que NO se redirige a inventory (seguimos en login)
    assert "inventory" not in driver.current_url, "ERROR: El sistema permitio el acceso con credenciales invalidas"
    print("ASSERT 4 OK - No hubo redireccion, acceso denegado correctamente")

    # Captura de pantalla
    driver.save_screenshot("screenshots/ejercicio3_login_incorrecto.png")
    print("Captura guardada: screenshots/ejercicio3_login_incorrecto.png")

    print("\n✓ Ejercicio 3 - Login Incorrecto: EXITOSO")

except AssertionError as e:
    print(f"\n✗ FALLO: {e}")
    driver.save_screenshot("screenshots/ejercicio3_error.png")

finally:
    time.sleep(2)
    driver.quit()