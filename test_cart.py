import pytest
from playwright.sync_api import sync_playwright
from conftest import add_product_to_cart, go_to_cart, fill_in_personal_info

def test_add_to_cart(login):
    """Verifies that a product can be added to the cart successfully."""
    page = login
    add_product_to_cart(page)

    button = page.locator("[data-test=\"remove-sauce-labs-fleece-jacket\"]")
    assert button.is_visible()
    assert button.text_content().lower() == "remove"
    print("✅ Product was added to the cart")


def test_product_visible_in_cart(login):
    """Checks that the product badge is visible after adding a product to the cart."""
    page = login
    add_product_to_cart(page)
    go_to_cart(page)

    badge = page.locator('.shopping_cart_badge')
    assert badge.is_visible()
    print("✅ Product is visible in the cart")


def test_checkout_form_submission(login):
    """
    Verifies that the checkout form can be submitted
    and the user is taken to the overview page.
    """
    page = login
    add_product_to_cart(page)
    go_to_cart(page)
    fill_in_personal_info(page)

    title = page.locator('.title')
    assert title.inner_text() == "Checkout: Overview"

    print("✅ Form was sent successfully")



