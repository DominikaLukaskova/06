import pytest
from playwright.sync_api import sync_playwright

def test_successful_login(login):
    """
    Verifies that login with valid credentials redirects
    the user to the main page.
    """
    page = login
    assert "inventory" in page.url, "❌ Login wasn't successful"
    print("✅ Login was successful")


def test_correct_number_of_products(login):
    """
    Verifies that exactly 6 products are displayed on the inventory page.
    """
    page = login
    count = page.locator('.inventory_item').count()
    assert count == 6, f"❌ Expected 6 products, but found {count}"
    print("✅ Number of items is correct")



  