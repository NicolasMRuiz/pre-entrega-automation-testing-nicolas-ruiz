import pytest
from utils.selenium_utils import (
    login,
    is_logged_in,
    get_inventory_title,
    first_product_info,
    add_first_product_to_cart,
    cart_count,
    go_to_cart,
    get_cart_items,
)

@pytest.mark.order(1)
def test_login_success(driver, base_url):
    login(driver)
    assert is_logged_in(driver), "No se logró iniciar sesión o URL incorrecta"
    title = get_inventory_title(driver)
    assert "Products" in title, f"Título de inventario inesperado: {title}"

@pytest.mark.order(2)
def test_inventory_has_products(driver):
    login(driver)
    assert is_logged_in(driver)
    title = get_inventory_title(driver)
    assert "Products" in title

    name, price, _ = first_product_info(driver)
    assert name, "No se encontró nombre del primer producto"
    assert price.startswith("$"), f"Precio inesperado: {price}"
    print(f"Primer producto: {name} — {price}")

@pytest.mark.order(3)
def test_add_product_and_verify_cart(driver):
    login(driver)
    assert is_logged_in(driver)

    initial_count = cart_count(driver)

    name, price, add_btn = first_product_info(driver)
    add_btn.click()

    new_count = cart_count(driver)
    assert new_count == initial_count + 1, f"Contador esperado {initial_count+1}, obtenido {new_count}"

    go_to_cart(driver)
    items = get_cart_items(driver)
    assert len(items) >= 1, "No hay items en el carrito"

    cart_item_name = items[0].find_element('class name', 'inventory_item_name').text
    assert name in cart_item_name, f"El item en el carrito ({cart_item_name}) no coincide con el agregado ({name})"
