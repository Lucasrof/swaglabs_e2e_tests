from playwright.sync_api import Page
from pages.base_page import BasePage

class InventoryPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.inventory_items = page.locator(".inventory_item")
        self.add_to_cart_buttons = page.locator("button.btn_inventory")
        self.remove_to_cart_buttons = page.locator("button.cart_button")
        self.cart_badge = page.locator(".shopping_cart_badge")

    def add_product_to_cart(self, product_index: int):
        """Adiciona um produto ao carrinho pelo índice."""
        self.add_to_cart_buttons.nth(product_index).click()

    def remove_product_to_cart(self, product_index: int):
        """Remove um produto do carrinho pelo índice."""    
        self.remove_to_cart_buttons.nth(product_index).click()

    def get_cart_item_count(self):
        """Retorna o número de itens no carrinho."""
        if self.cart_badge.is_visible():
            return int(self.cart_badge.inner_text())
        return 0

    def get_product_name(self, product_index: int):
        """Retorna o nome do produto pelo índice."""
        return self.inventory_items.nth(product_index).locator(".inventory_item_name").inner_text()