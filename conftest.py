import os
import pytest
from playwright.sync_api import sync_playwright
from config import BASE_URL, TIMEOUT

os.makedirs("screenshots", exist_ok=True)

@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        yield browser
        browser.close()


@pytest.fixture(scope="function")
def browser_context(browser):
    context = browser.new_context()
    context.set_default_timeout(TIMEOUT)
    yield context
    context.close()


@pytest.fixture(scope="function")
def page(browser_context, request):
    page = browser_context.new_page()
    page.goto(BASE_URL)
    yield page

    # Take screenshot if the test failed
    if request.node.rep_call.failed if hasattr(request.node, "rep_call") else False:
        screenshot_path = f"screenshots/{request.node.name}.png"
        page.screenshot(path=screenshot_path)

    page.close()


@pytest.fixture(scope="function")
def logged_in_page(page):
    """Returns a page already logged in as standard_user."""
    from pages.login_page import LoginPage
    login = LoginPage(page)
    login.login_and_wait_for_inventory("standard_user", "secret_sauce")
    return page


# Hook needed so `request.node.rep_call` is available above
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)