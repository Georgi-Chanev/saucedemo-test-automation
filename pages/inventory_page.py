from pages.base_page import BasePage


class InventoryPage(BasePage):
    TITLE           = ".title"
    ITEMS           = ".inventory_item"
    ITEM_NAMES      = ".inventory_item_name"
    ITEM_PRICES     = ".inventory_item_price"
    ADD_TO_CART_BTN = "button[id^='add-to-cart']"
    CART_BADGE      = ".shopping_cart_badge"
    CART_ICON       = ".shopping_cart_link"
    SORT_DROPDOWN   = ".product_sort_container"
    BURGER_MENU     = "#react-burger-menu-btn"
    LOGOUT_LINK     = "#logout_sidebar_link"

    def get_page_title(self) -> str:
        return self.page.inner_text(self.TITLE)

    def get_all_item_names(self) -> list[str]:
        return self.page.locator(self.ITEM_NAMES).all_inner_texts()

    def get_all_prices(self) -> list[float]:
        raw = self.page.locator(self.ITEM_PRICES).all_inner_texts()
        return [float(p.replace("$", "")) for p in raw]

    def get_item_count(self) -> int:
        return self.page.locator(self.ITEMS).count()

    def add_item_to_cart(self, index: int = 0):
        buttons = self.page.locator(self.ADD_TO_CART_BTN)
        buttons.nth(index).click()

    def add_all_items_to_cart(self):
        count = self.page.locator(self.ADD_TO_CART_BTN).count()
        for i in range(count):
            # Re-query each time because DOM updates after each click
            self.page.locator(self.ADD_TO_CART_BTN).first.click()

    def get_cart_badge_count(self) -> int:
        if not self.page.is_visible(self.CART_BADGE):
            return 0
        return int(self.page.inner_text(self.CART_BADGE))

    def go_to_cart(self):
        self.page.click(self.CART_ICON)

    def sort_by(self, option: str):
        """Options: 'az', 'za', 'lohi', 'hilo'"""
        self.page.select_option(self.SORT_DROPDOWN, option)

    def logout(self):
        self.page.click(self.BURGER_MENU)
        self.page.click(self.LOGOUT_LINK)
