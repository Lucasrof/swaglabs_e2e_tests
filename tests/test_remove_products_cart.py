import yaml
import time

from pages.login_page import LoginPage
from playwright.sync_api import Page, expect
from utils.logger import setup_logger
from pages.inventory_page import InventoryPage

def load_config():
    with open("config/config.yaml", "r") as file:
        return yaml.safe_load(file)
    
def test_remove_products_cart(page: Page):
    config = load_config()
    logger = setup_logger()
    login_page = LoginPage(page)
    login_page.navigate(config["base_url"])
    inventory_page = InventoryPage(page)
    login_page.login(config["credentials"]["username"], config["credentials"]["password"])
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    
    #adicionando produto ao carrinho:
    inventory_page.add_product_to_cart(0)
    inventory_page.add_product_to_cart(1)
    inventory_page.add_product_to_cart(2)

    #checa se a quantidade de produtos adicioanda no carrinho está correta
    cart_count = inventory_page.get_cart_item_count()
    assert cart_count == 3, f"Não foram inseridos produtos no carrinho, a quantidade de produtos contabilizadas no carrinho é {cart_count}" 
    # print(logger.info(f"A quantidade de produtos adicionados no carrinho é: {cart_count}"))

    #navega até a página do carrinho e verficia a url
    page.locator("[data-test=\"shopping-cart-link\"]").click()
    expect(page).to_have_url("https://www.saucedemo.com/cart.html")

    #remove os 03 produtos inseridos no carrinho e retorna para o shopping
    inventory_page.remove_product_to_cart(2)
    inventory_page.remove_product_to_cart(1)
    inventory_page.remove_product_to_cart(0)

    #cart_counte após a remoção dos itens
    cart_count = inventory_page.get_cart_item_count()

    #verifica se os produtos foram removidos do carrinho, se sim retorna para a página 'inventory'
    if cart_count == 0:
           page.locator("[data-test=\"continue-shopping\"]").click()
           expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
           page.wait_for_timeout(1000)
    else:
        print(logger.info, f"O carrinho ainda contém {cart_count} produtos!")
    
