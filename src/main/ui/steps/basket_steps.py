import allure
from ui.pages.basket_page import BasketPage
from playwright.sync_api import Page


class BasketSteps:
    def __init__(self, page: Page):
        self.page = page
        self.basket = BasketPage(page)

    @allure.step("Нажимаем кнопку чекаут")
    def press_checkout(self):
        self.basket.press_checkout()
        return self

    @allure.step("Получаем имя")
    def get_item_names(self):
        return self.basket.get_item_names()


    @allure.step("Удаляем товар")
    def remove_button(self, product_name: str):
        self.basket.remove_button(product_name)
        return self

    @allure.step("Получаем цену товара")
    def get_item_prices(self):
        return self.basket.get_item_prices()


    @allure.step("Сумма всех товаров")
    def sum_item_prices(self):
        return self.basket.sum_item_prices()


    @allure.step ("Проверяем что товар в корзине")
    def expect_item_in_cart(self, product_name: str):
        self.basket.expect_item_in_cart(product_name)
        return self

    @allure.step ("Проверяем что товара нет в корзине")
    def expect_item_not_in_cart(self, product_name: str):
        self.basket.expect_item_not_in_cart(product_name)
        return self

