import pytest
from playwright.sync_api import sync_playwright
from conftest import add_product_to_cart, go_to_cart, fill_in_personal_info, e2e_finish

def test_e2e(login):
    """
    Full end-to-end test from login to completing an order.
    Verifies that the 'Thank you' message is shown after the checkout.
    """
    page = login
    add_product_to_cart(page)  
    go_to_cart(page)
    fill_in_personal_info(page)
    e2e_finish(page)

    header = page.locator("h2.complete-header")
    assert header.inner_text() == "Thank you for your order!"

    print("✅ Order was created and sent successfully")