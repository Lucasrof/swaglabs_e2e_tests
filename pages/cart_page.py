from playwright.sync_api import Page

class CartPage:
    def __init__(self, page: Page):
        self.page = page
        self.cart_items = page.locator('.cart_item')
        self.cart_item_names = page.locator('.inventory_item_name')
        self.checkout_button = page.locator('#checkout')
        self.first_name_input = page.locator('#first-name')
        self.last_name_input = page.locator('#last-name')
        self.postal_code_input = page.locator('#postal-code')
        self.continue_button = page.locator('#continue')
        self.finish_button = page.locator('#finish')
        self.order_confirmation_message = page.locator('.complete-header')

    def get_cart_item_names(self):
        """Retorna a lista de nomes dos itens no carrinho."""
        return [self.cart_item_names.nth(i).inner_text() for i in range(self.cart_item_names.count())]

    def click_checkout(self):
        """Clica no botão de checkout."""
        self.checkout_button.click()

    def fill_checkout_information(self, first_name: str, last_name: str, postal_code: str):
        """Preenche as informações de checkout."""
        self.first_name_input.fill(first_name)
        self.last_name_input.fill(last_name)
        self.postal_code_input.fill(postal_code)
        self.continue_button.click()

    def finish_checkout(self):
        """Clica no botão de finalizar compra."""
        self.finish_button.click()

    def get_order_confirmation_message(self):
        """Retorna a mensagem de confirmação do pedido."""
        return self.order_confirmation_message.inner_text()