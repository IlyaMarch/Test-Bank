import allure
from ui.pages.checkout_page import CheckoutPage
from playwright.sync_api import Page


class CheckoutSteps:
    def __init__(self, page: Page):
        self.page = page
        self.checkout = CheckoutPage(page)

    @allure.step("Заполняем данные {name}")
    def check_info(self, name: str, lastname: str, postalcode: str):
        self.checkout.check_info(name, lastname, postalcode)
        return self

    @allure.step("Нажимаем кнопку финиш")
    def press_finish(self):
        self.checkout.press_finish()
        return self

    @allure.step("Получаем сообщние успеха")
    def success_message(self):
        return self.checkout.success_message()


    @allure.step("Получаем сообщение ошибки")
    def error_message(self):
        return self.checkout.error_message()


    @allure.step("Получаем сумму товаров")
    def item_total_text(self):
        return self.checkout.item_total_text()


    @allure.step("Получаем сумму товаров с ожиданием")
    def item_total_text_after(self):
        return self.checkout.item_total_text_after()
