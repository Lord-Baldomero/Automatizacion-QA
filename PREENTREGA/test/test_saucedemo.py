from utils.helpers import login
from selenium.webdriver.support.ui import WebDriverWait
from selenium .webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC



def test_login( driver ):
    login(driver, "standard_user", "secret_sauce")

    assert "inventory.html" in driver.current_url
    
    title = driver.find_element(By.CLASS_NAME, "title").text
    assert title == "Products"






def test_catalogo_productos( driver):
    login(driver, "standar_user", "secret_sauce")

    title = driver.find_element(By.CLASS_NAME, "title").text
    assert title == "Products"

    #validar productos
    productos = driver.find_elements(By.CSS_SELECTOR, "[data-test='inventory-item']")

    assert len(productos) > 0

    nombre = productos[driver.find_element(By.CSS_SELECTOR, "inventory-name-id")]





def test_agregar_al_carrito( driver ):
        login(driver , "standar_user", "secret_sauce")
        wait = WebDriverWait(driver , 10)
        nombre_producto = driver.find_element(By.CLASS_NAME, "inventory_item_name").text

        #agregar producto
        btn_add = wait.until(
            EC.element_to_be_clickeable((By.XPATH,"//button[contains(text(),'Add to cart')]"))
        )
        btn_add.click()

        #validar contador

        badge = driver.find_element(By.CLASS_NAME, "shoppig_cart_badge")
        assert badge.text == "1"

        driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

        #validar productos en el carrito
        producto_carrito = driver.find_element(By.CLASS_NAME, "inventory_item_name").text
        assert producto_carrito.text == nombre_producto

        