import pytest
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage, CheckoutPage


class TestCart:

    def test_added_item_appears_in_cart(self, logged_in_page):
        """Item appears in th e cart."""
        inventory = InventoryPage(logged_in_page)
        names = inventory.get_all_item_names()
        inventory.add_item_to_cart(0)
        inventory.go_to_cart()

        cart = CartPage(logged_in_page)
        assert cart.get_item_count() == 1
        assert names[0] in cart.get_item_names()

    def test_cart_title_is_correct(self, logged_in_page):
        """Cart page shows the title."""
        inventory = InventoryPage(logged_in_page)
        inventory.go_to_cart()
        cart = CartPage(logged_in_page)
        assert cart.get_page_title() == "Your Cart"

    def test_remove_item_from_cart(self, logged_in_page):
        """Removing an item from cart reduces item count."""
        inventory = InventoryPage(logged_in_page)
        inventory.add_item_to_cart(0)
        inventory.go_to_cart()

        cart = CartPage(logged_in_page)
        assert cart.get_item_count() == 1
        cart.remove_item(0)
        assert cart.get_item_count() == 0

    def test_cart_price_matches_inventory_price(self, logged_in_page):
        """Price shown in cart matches the price shown on inventory page."""
        inventory = InventoryPage(logged_in_page)
        inventory_prices = inventory.get_all_prices()
        inventory.add_item_to_cart(0)
        inventory.go_to_cart()

        cart = CartPage(logged_in_page)
        cart_prices = cart.get_item_prices()
        assert cart_prices[0] == inventory_prices[0], "checking the prices for matches"

    def test_continue_shopping_returns_to_inventory(self, logged_in_page):
        """'Continue Shopping' button navigates back to inventory."""
        inventory = InventoryPage(logged_in_page)
        inventory.go_to_cart()
        cart = CartPage(logged_in_page)
        cart.continue_shopping()
        assert "inventory" in logged_in_page.url


class TestCheckout:

    def test_successful_checkout_flow(self, logged_in_page):
        """Full checkout flow completes successfully with valid data."""
        inventory = InventoryPage(logged_in_page)
        inventory.add_item_to_cart(0)
        inventory.go_to_cart()

        cart = CartPage(logged_in_page)
        cart.proceed_to_checkout()

        checkout = CheckoutPage(logged_in_page)
        checkout.fill_info("Georgi", "Stoyanov", "1000")
        checkout.continue_checkout()
        checkout.finish_checkout()

        assert "Thank you" in checkout.get_confirmation_text()

    def test_checkout_without_first_name_shows_error(self, logged_in_page):
        """Checkout without first name shows validation error."""
        inventory = InventoryPage(logged_in_page)
        inventory.add_item_to_cart(0)
        inventory.go_to_cart()

        cart = CartPage(logged_in_page)
        cart.proceed_to_checkout()

        checkout = CheckoutPage(logged_in_page)
        checkout.fill_info("", "Stoyanov", "1000")
        checkout.continue_checkout()

        assert "First Name" in checkout.get_error()

    def test_checkout_without_last_name_shows_error(self, logged_in_page):
        """Checkout without last name shows validation error."""
        inventory = InventoryPage(logged_in_page)
        inventory.add_item_to_cart(0)
        inventory.go_to_cart()

        cart = CartPage(logged_in_page)
        cart.proceed_to_checkout()

        checkout = CheckoutPage(logged_in_page)
        checkout.fill_info("Georgi", "", "1000")
        checkout.continue_checkout()

        assert "Last Name" in checkout.get_error()

    def test_checkout_without_postal_code_shows_error(self, logged_in_page):
        """Checkout without postal code shows validation error."""
        inventory = InventoryPage(logged_in_page)
        inventory.add_item_to_cart(0)
        inventory.go_to_cart()

        cart = CartPage(logged_in_page)
        cart.proceed_to_checkout()

        checkout = CheckoutPage(logged_in_page)
        checkout.fill_info("Georgi", "Stoyanov", "")
        checkout.continue_checkout()

        assert "Postal Code" in checkout.get_error()

    def test_checkout_total_is_displayed(self, logged_in_page):
        """Checkout overview page displays a total price."""
        inventory = InventoryPage(logged_in_page)
        inventory.add_item_to_cart(0)
        inventory.go_to_cart()

        cart = CartPage(logged_in_page)
        cart.proceed_to_checkout()

        checkout = CheckoutPage(logged_in_page)
        checkout.fill_info("Georgi", "Stoyanov", "1000")
        checkout.continue_checkout()

        total = checkout.get_total()
        assert "Total:" in total, "Total price should be displayed on checkout overview"
