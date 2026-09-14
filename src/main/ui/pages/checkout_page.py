from playwright.sync_api import Page, expect


class CheckoutPage:
    def __init__(self, page: Page):
        self.page = page
        self.first_name = page.locator('[data-test="firstName"]')
        self.last_name = page.locator('[data-test="lastName"]')
        self.postcode = page.locator('[data-test="postalCode"]')
        self.press_continue = page.locator('[data-test="continue"]')
        self.finish_button = page.locator('[data-test="finish"]')
        self.success_mess = page.locator('[data-test="complete-header"]')
        self.error_mess = page.locator('[data-test="error"]')
        self.item_total = page.locator('[data-test="subtotal-label"]')

    def check_info(self, name: str, lastname: str, postalcode: str):
        self.first_name.fill(name)
        self.last_name.fill(lastname)
        self.postcode.fill(postalcode)
        self.press_continue.click()

    def press_finish(self):
        self.finish_button.click()

    def success_message(self):
        return self.success_mess.inner_text()

    def error_message(self):
        return self.error_mess.inner_text()

    def item_total_text(self):
        price = self.item_total.inner_text()
        return float(price.replace("Item total: $", ""))

    def item_total_text_after(self):
        expect(self.item_total).to_be_visible()
        price = self.item_total.inner_text()
        return float(price.replace("Item total: $", ""))





