from playwright.sync_api import Page, expect
from ui.pages.base_page import BasePage


class BasketPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.cart_link = page.locator('[data-test="shopping-cart-link"]')
        self.checkout = page.locator('[data-test="checkout"]')
        self.item_cards = page.locator(".cart_item")
        self.error_message = page.locator('[data-test="error"]')
        self.inventory_card = page.locator(".cart_item")


    def press_checkout(self):
        self.checkout.click()

    def get_item_names(self):
        return self.inventory_card.locator(".inventory_item_name").all_text_contents()

    def remove_button(self, product_name: str):
        card = self.inventory_card.filter(has_text=product_name)
        button = card.locator("button")
        if button.inner_text() == "Remove":
            button.click()
        return button

    def get_item_prices(self) -> list[float]:
        get_price = self.inventory_card.locator(".inventory_item_price").all_text_contents()
        return [float(p.replace("$", "")) for p in get_price]

    def sum_item_prices(self):
        get_price = self.inventory_card.locator(".inventory_item_price").all_text_contents()
        return sum([float(p.replace("$", "")) for p in get_price])

    def expect_item_in_cart(self, product_name: str):
        card = self.item_cards.filter(has_text=product_name)
        expect(card).to_be_visible()

    def expect_item_not_in_cart(self, product_name: str):
        card = self.item_cards.filter(has_text=product_name)
        expect(card).not_to_be_visible()









