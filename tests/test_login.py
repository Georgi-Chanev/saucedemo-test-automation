import pytest
from pages.login_page import LoginPage
from config import USERS


class TestLogin:

    def test_successful_login(self, page):
        """Standard user can log in and lands on inventory page."""
        login = LoginPage(page)
        login.login_and_wait_for_inventory(USERS["standard"]["username"], USERS["standard"]["password"])
        assert "inventory" in page.url, "Expected to land on inventory page after login"

    def test_locked_out_user_sees_error(self, page):
        """Locked out user receives an appropriate error message."""
        login = LoginPage(page)
        login.login(USERS["locked"]["username"], USERS["locked"]["password"])
        assert login.is_error_visible(), "Error message should be visible for locked user"
        assert "locked out" in login.get_error_message().lower()

    def test_wrong_password_shows_error(self, page):
        """Incorrect password produces an error message."""
        login = LoginPage(page)
        login.login("standard_user", "wrong_password")
        assert login.is_error_visible(), "Error message should be visible for wrong password"

    def test_empty_username_shows_error(self, page):
        """Submitting without username produces an error."""
        login = LoginPage(page)
        login.login("", "secret_sauce")
        assert login.is_error_visible()
        assert "username" in login.get_error_message().lower()

    def test_empty_password_shows_error(self, page):
        """Submitting without password produces an error."""
        login = LoginPage(page)
        login.login("standard_user", "")
        assert login.is_error_visible()
        assert "password" in login.get_error_message().lower()

    def test_empty_fields_show_error(self, page):
        """Submitting with both fields empty produces an error."""
        login = LoginPage(page)
        login.login("", "")
        assert login.is_error_visible()

    def test_logout_redirects_to_login(self, logged_in_page):
        """User can log out and is redirected back to login page."""
        from pages.inventory_page import InventoryPage
        inventory = InventoryPage(logged_in_page)
        inventory.logout()
        assert logged_in_page.url == "https://www.saucedemo.com/"

    
