import yaml


from playwright.sync_api import Page, expect
from utils.logger import setup_logger
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

def load_config():
    with open("config/config.yaml", "r") as file:
        return yaml.safe_load(file)
    
def test_add_products_in_cart(page: Page):
    config = load_config()
    logger = setup_logger()
    login_page = LoginPage(page)
    login_page.navigate(config["base_url"])
    inventory_page = InventoryPage(page)
    login_page.login(config["credentials"]["username"], config["credentials"]["password"])
    #valida se o login foi realizado com sucesso e se chegamos a página de inventário
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")

    #selecionar os dois produtos
    inventory_page.add_product_to_cart(0)
    inventory_page.add_product_to_cart(1)
    inventory_page.add_product_to_cart(2)

    # checa a quantidade de produtos que foram adicionados no carrinho
    cart_count = inventory_page.get_cart_item_count()

    #verificar se a quantidade de produtos inserios no carrinho é identico a 2, caso não seja retorna 
    #uma informação de erro com a quantidade de produtos inseridos;
    assert cart_count == 3, f"Esperado 3 itens no carrinho, mas foram inseridos {cart_count}"
   
    ## veriica o nome dos produtos inseridos no carrinho:
    # inventory_page.add_product_to_cart(0)
    product_name1 = inventory_page.get_product_name(0)
    # inventory_page.add_product_to_cart(1)
    product_name2 = inventory_page.get_product_name(1)
    print(logger.info(f"Produtos adicionados ao carrinho: Produto 1 = {product_name1}, Produto 2 = {product_name2}"))
