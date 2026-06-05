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

    # 2. Login con credenciales validas
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    time.sleep(2)

    # 3. Esperar lista de productos
    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".inventory_list")))

    # ASSERT 1: Verificar que hay productos en la lista (localizador: CSS Selector)
    productos = driver.find_elements(By.CSS_SELECTOR, ".inventory_item")
    assert len(productos) > 0, "ERROR: No se encontraron productos en la lista"
    print(f"ASSERT 1 OK - Se encontraron {len(productos)} productos en la lista")

    # 4. Obtener nombre del primer producto (localizador: CSS Selector)
    nombre_producto = driver.find_element(By.CSS_SELECTOR, ".inventory_item:first-child .inventory_item_name").text
    print(f"Producto seleccionado: {nombre_producto}")

    # 5. Agregar primer producto al carrito (localizador: XPath)
    btn_agregar = driver.find_element(By.XPATH, "(//button[contains(@class,'btn_inventory')])[1]")
    assert btn_agregar.text == "Add to cart", f"ERROR: El boton no dice 'Add to cart': '{btn_agregar.text}'"
    print("ASSERT 2 OK - Boton 'Add to cart' visible antes de agregar")
    btn_agregar.click()
    time.sleep(1)

    # ASSERT 3: Verificar que el badge del carrito muestra 1 (localizador: CSS Selector)
    badge = driver.find_element(By.CSS_SELECTOR, ".shopping_cart_badge")
    assert badge.text == "1", f"ERROR: El carrito deberia tener 1 item pero tiene '{badge.text}'"
    print("ASSERT 3 OK - Badge del carrito muestra:", badge.text)

    # ASSERT 4: Verificar que el boton cambio a Remove (localizador: XPath)
    btn_remove = driver.find_element(By.XPATH, "(//button[contains(@class,'btn_inventory')])[1]")
    assert btn_remove.text == "Remove", f"ERROR: El boton deberia decir 'Remove' pero dice '{btn_remove.text}'"
    print("ASSERT 4 OK - Boton cambio a 'Remove' correctamente")

    # Captura de pantalla
    driver.save_screenshot("screenshots/ejercicio4_carrito_productos.png")
    print("Captura guardada: screenshots/ejercicio4_carrito_productos.png")

    print("\n✓ Ejercicio 4 - Agregar Producto al Carrito: EXITOSO")

except AssertionError as e:
    print(f"\n✗ FALLO: {e}")
    driver.save_screenshot("screenshots/ejercicio4_error.png")

finally:
    time.sleep(2)
    driver.quit()