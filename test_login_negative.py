def test_login_negative(page):
    """
    Tests an unsuccessful login attempt and verifies
    that an appropriate error message is displayed.
    """
    page.goto("https://www.saucedemo.com/")

    page.fill('[data-test="username"]', "error_user")
    page.fill('[data-test="password"]', "error_password")
    page.click('[data-test="login-button"]')

    error_message = page.locator('[data-test="error"]')
    assert error_message.is_visible()
    assert "Username and password do not match any user" in error_message.inner_text()

    print("✅ Error message is displayed")

