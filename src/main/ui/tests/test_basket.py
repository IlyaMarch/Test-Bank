from ui.steps.basket_steps import BasketSteps
from ui.steps.catalog_steps import CatalogSteps
from ui.steps.checkout_steps import CheckoutSteps


def test_add_item_and_check_in_cart(page):
    steps = CatalogSteps(page)
    basket = BasketSteps(page)

    steps.login("standard_user", "secret_sauce")
    steps.add_to_cart("Sauce Labs Backpack")

    steps.open_link()
    basket.expect_item_in_cart("Sauce Labs Backpack")


def test_add_items_and_check_in_cart(page):
    steps = CatalogSteps(page)
    basket = BasketSteps(page)

    steps.login("standard_user", "secret_sauce")

    steps.add_to_cart("Sauce Labs Fleece Jacket")
    steps.add_to_cart("Sauce Labs Bolt T-Shirt")

    steps.open_link()
    basket.expect_item_in_cart("Sauce Labs Fleece Jacket")
    basket.expect_item_in_cart("Sauce Labs Bolt T-Shirt")


def test_remove_item_from_cart(page):
    steps = CatalogSteps(page)
    basket = BasketSteps(page)

    steps.login("standard_user", "secret_sauce")
    steps.add_to_cart("Sauce Labs Fleece Jacket")

    steps.open_link()
    basket.expect_item_in_cart("Sauce Labs Fleece Jacket")
    basket.remove_button("Sauce Labs Fleece Jacket")
    basket.expect_item_not_in_cart("Sauce Labs Fleece Jacket")

def test_remove_item_from_cart_v2(page):
    steps = CatalogSteps(page)
    basket = BasketSteps(page)

    steps.login("standard_user", "secret_sauce")
    steps.add_to_cart("Sauce Labs Backpack")
    steps.add_to_cart("Test.allTheThings() T-Shirt (Red)")

    steps.open_link()
    basket.expect_item_in_cart("Sauce Labs Backpack")
    basket.expect_item_in_cart("Test.allTheThings() T-Shirt (Red)")

    basket.remove_button("Sauce Labs Backpack")
    basket.remove_button("Test.allTheThings() T-Shirt (Red)")
    basket.expect_item_not_in_cart("Sauce Labs Backpack")
    basket.expect_item_not_in_cart("Test.allTheThings() T-Shirt (Red)")


def test_checkout_multiple_items(page):
    steps = CatalogSteps(page)
    basket = BasketSteps(page)
    checkout = CheckoutSteps(page)

    steps.login("standard_user", "secret_sauce")
    steps.add_to_cart("Sauce Labs Bike Light")
    steps.add_to_cart("Sauce Labs Bolt T-Shirt")

    steps.open_link()
    basket.expect_item_in_cart("Sauce Labs Bike Light")
    basket.expect_item_in_cart("Sauce Labs Bolt T-Shirt")
    before_check_sum = basket.sum_item_prices()

    basket.press_checkout()
    checkout.check_info(name="Test", lastname="User", postalcode="12345")

    checkout_total = checkout.item_total_text_after()
    assert checkout_total == before_check_sum, "Сумма товаров в Checkout не совпадает с корзиной"

    checkout.press_finish()
    assert checkout.success_message() == "Thank you for your order!"


def test_checkout_without_items(page):
    steps = CatalogSteps(page)
    basket = BasketSteps(page)
    checkout = CheckoutSteps(page)

    steps.login("standard_user", "secret_sauce")

    steps.open_link()
    items = basket.get_item_names()
    assert len(items) == 0, "Корзина не пуста"

    basket.press_checkout()
    checkout.check_info(name="Test", lastname="User", postalcode="")

    error_text = checkout.error_message()
    assert error_text != "", "Ожидалась ошибка при оформлении пустой корзины"



