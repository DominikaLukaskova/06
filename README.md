# Project - Automation Tests

This is a UI test automation project using **Playwright** and **Pytest**. It tests various user actions on [SauceDemo.com](https://www.saucedemo.com), a public website used for testing.

---

## Project Structure

```plaintext
├── conftest.py               # Fixtures and helper functions
├── test_cart.py              # Tests related to adding/viewing products in cart
├── test_login_positive.py    # Valid login and product count verification
├── test_login_negative.py    # Invalid login attempt test
├── test_e2e.py               # Full purchase flow (E2E)
├── requirements.txt          # Project dependencies
└── README.md                 # Project documentation
```

## Requirements

All required Python packages are listed in requirements.txt.


## How to Run the Tests

1. Run all tests: ```pytest```

2. Run a specific test file: ```pytest test_cart.py```
