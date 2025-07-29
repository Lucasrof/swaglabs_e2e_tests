import yaml

from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from utils.logger import setup_logger

def load_config():
    with open("config/config.yaml", "r") as file:
        return yaml.safe_load(file)

def test_checkout_cart_page(page: Page):
    # Login com usuário válido
    config = load_config()
    logger = setup_logger()
    login_page = LoginPage(page)
    login_page.navigate(config["base_url"])
    login_page.login(config["credentials"]["username"], config["credentials"]["password"])        
    inventory_page = InventoryPage(page)
    cart_page = CartPage(page)

    # Capturar nomes dos produtos antes de adicionar ao carrinho
    expected_items = [
        inventory_page.get_product_name(0),  # Primeiro produto
        inventory_page.get_product_name(1),  # Segundo produto
        inventory_page.get_product_name(2)   # Terceiro produto
    ]

    # Adicionar produtos ao carrinho na página de inventário
    inventory_page.add_product_to_cart(0)
    inventory_page.add_product_to_cart(1)
    inventory_page.add_product_to_cart(2)

    # Acessar a página do carrinho
    page.locator("[data-test=\"shopping-cart-link\"]").click()
    expect(page).to_have_url("https://www.saucedemo.com/cart.html")
    
    # Aguardar o carregamento da página do carrinho
    page.wait_for_selector('.cart_item', timeout=5000)

    # Instanciar a CartPage e verificar os itens no carrinho
    cart_items = cart_page.get_cart_item_names()
    assert sorted(cart_items) == sorted(expected_items), f"Esperado {expected_items}, mas encontrou {cart_items}"

    # Iniciar o checkout
    cart_page.click_checkout()
    
    # Preencher informações de checkout
    cart_page.fill_checkout_information("Lucas", "Rodrigues", "12345")
    expect(page).to_have_url("https://www.saucedemo.com/checkout-step-two.html")

    #Verificar os produtos adicionados no carrinho
    payment_items = cart_page.get_cart_item_names()
    assert sorted(payment_items) == sorted(expected_items), f"Esperado {expected_items}, mas encontrou {payment_items}"

    # Finalizar a compra
    cart_page.finish_checkout()
    
    # Verificar a mensagem de confirmação
    confirmation_message = cart_page.get_order_confirmation_message()
    expected_message = "Thank you for your order!"
    assert confirmation_message == expected_message, f"Esperado '{expected_message}', mas encontrou '{confirmation_message}'"