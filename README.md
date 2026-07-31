# SauceDemo Test Automation

Automated test suite for [SauceDemo](https://www.saucedemo.com) — a demo e-commerce web application.

## Tech Stack

- **Language:** Python 3.10+
- **Framework:** Pytest
- **Browser automation:** Playwright
- **Pattern:** Page Object Model (POM)

## Project Structure

```
├── pages/
│   ├── base_page.py       # Base class with shared helpers
│   ├── login_page.py      # Login page interactions
│   ├── inventory_page.py  # Product listing page
│   └── cart_page.py       # Cart and checkout pages
├── tests/
│   ├── test_login.py      # Login flow tests
│   ├── test_inventory.py  # Inventory and sorting tests
│   └── test_cart.py       # Cart and checkout tests
├── conftest.py            # Pytest fixtures (browser, page, logged_in_page)
├── config.py              # URLs, credentials, timeouts
├── requirements.txt
└── README.md
```

## Installation

```bash
# Clone the repo
git clone https://github.com/Georgi-Chanev/saucedemo-test-automation.git
cd saucedemo-test-automation

# Install dependencies
pip install -r requirements.txt

# Install Playwright browsers
playwright install chromium
```

## Running Tests

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest tests/test_login.py -v

# Run in headed mode (see the browser)
pytest --headed

# Run with HTML report
pytest --html=report.html
```

## Test Coverage

| Area | Tests |
|---|---|
| Login | Valid login, locked user, wrong credentials, empty fields, logout |
| Inventory | Page title, item count, add to cart, cart badge, sorting (A-Z, Z-A, price) |
| Cart | Item appears in cart, remove item, price match, continue shopping |
| Checkout | Full flow, missing first/last name, missing postal code, total displayed |

## Design Decisions

- **Page Object Model** separates page interactions from test logic, making tests easier to maintain when the UI changes.
- **Session-scoped browser, function-scoped page** — browser is reused across the session for speed; each test gets a fresh page to avoid state bleed.
- **`logged_in_page` fixture** handles login once per test that needs it, avoiding repetition.
- **Config file** centralises URLs, credentials and timeouts — no hardcoded values in tests.
- **Automatic screenshot on failure** — a pytest hook captures the test outcome and the `page` fixture saves a screenshot to `screenshots/` whenever a test fails, making it easier to debug failures without rerunning locally.

## Known Limitations

- Tests run against the live SauceDemo site — no mock server. If the site is down, tests will fail.
- `problem_user` and `performance_glitch_user` behaviours are not covered.
- No parallel execution configured.
- No CI/CD pipeline set up yet.

## What I Would Improve With More Time

- Add `pytest-xdist` for parallel test execution.
- Add a GitHub Actions workflow for CI.
- Cover `problem_user` edge cases (broken images, wrong sorting).
- Add API-level tests if a backend API becomes available.
```
