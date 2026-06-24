import pytest


@pytest.mark.ui
@pytest.mark.smoke
def test_user_can_add_product_to_cart(logged_in_user, cart_page):
    product_name = "Sauce Labs Backpack"

    logged_in_user.add_product_to_cart_by_name(product_name)
    logged_in_user.open_cart()

    cart_page.should_be_opened()
    cart_page.should_have_product(product_name)
    cart_page.should_have_items_count(1)