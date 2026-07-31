import pytest
from pages.inventory_page import InventoryPage


class TestInventory:

    def test_inventory_page_title(self, logged_in_page):
        """Inventory page shows correct title."""
        inventory = InventoryPage(logged_in_page)
        assert inventory.get_page_title() == "Products"

    def test_inventory_shows_six_items(self, logged_in_page):
        """Inventory page displays exactly 6 products."""
        inventory = InventoryPage(logged_in_page)
        assert inventory.get_item_count() == 6, f"Expected 6 items, got {inventory.get_item_count()}"

    def test_adding_item_updates_cart_badge(self, logged_in_page):
        """Adding one item increments cart badge to 1."""
        inventory = InventoryPage(logged_in_page)
        assert inventory.get_cart_badge_count() == 0, "Cart should be empty on start"
        inventory.add_item_to_cart(0)
        assert inventory.get_cart_badge_count() == 1, "Cart badge should show 1 after adding item"

    def test_adding_all_items_updates_badge(self, logged_in_page):
        """Adding all 6 items results in badge count of 6."""
        inventory = InventoryPage(logged_in_page)
        inventory.add_all_items_to_cart()
        assert inventory.get_cart_badge_count() == 6

    def test_sort_by_name_az(self, logged_in_page):
        """Products sorted are in ascending alphabetical order."""
        inventory = InventoryPage(logged_in_page)
        inventory.sort_by("az")
        names = inventory.get_all_item_names()
        assert names == sorted(names), "Products should be sorted A-Z"

    def test_sort_by_name_za(self, logged_in_page):
        """Products sorted are in descending alphabetical order."""
        inventory = InventoryPage(logged_in_page)
        inventory.sort_by("za")
        names = inventory.get_all_item_names()
        assert names == sorted(names, reverse=True), "Products should be sorted Z-A"

    def test_sort_by_price_low_to_high(self, logged_in_page):
        """Products sorted by price low-to-high are in ascending price order."""
        inventory = InventoryPage(logged_in_page)
        inventory.sort_by("lohi")
        prices = inventory.get_all_prices()
        assert prices == sorted(prices), "Checking"

    def test_sort_by_price_high_to_low(self, logged_in_page):
        """Products sorted by price high-to-low are in descending price order."""
        inventory = InventoryPage(logged_in_page)
        inventory.sort_by("hilo")
        prices = inventory.get_all_prices()
        assert prices == sorted(prices, reverse=True), "Prices should be sorted high to low"

    def test_all_prices_are_positive(self, logged_in_page):
        """All product prices are positive numbers."""
        inventory = InventoryPage(logged_in_page)
        prices = inventory.get_all_prices()
        assert all(p > 0 for p in prices), f"All prices should be positive, got: {prices}"
