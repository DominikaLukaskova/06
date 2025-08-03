import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        yield browser
        browser.close()

@pytest.fixture
def page(browser):
    context = browser.new_context()
    page = context.new_page()
    yield page
    context.close()

@pytest.fixture
def login(page):
    page.goto("https://www.saucedemo.com/")
    page.fill('[data-test="username"]', "standard_user")
    page.fill('[data-test="password"]', "secret_sauce")
    page.click('[data-test="login-button"]')
    return page


# Helpers
def add_product_to_cart(page):
    """Adds Sauce Labs Fleece Jacket to the cart."""  
    page.click('[data-test="add-to-cart-sauce-labs-fleece-jacket"]')

def go_to_cart(page):
    """Navigates to the shopping cart page."""
    page.click('.shopping_cart_link')

def fill_in_personal_info(page):
    """
    Fills in the personal information form during checkout and proceeds to the overview step.
    """
    page.click('[data-test="checkout"]')
    page.fill('[data-test="firstName"]', "Test")
    page.fill('[data-test="lastName"]', "User")
    page.fill('[data-test="postalCode"]', "12345")
    page.click('[data-test="continue"]')

def e2e_finish(page):
    """Clicks the finish button to complete the checkout process."""
    page.click('[data-test="finish"]')

