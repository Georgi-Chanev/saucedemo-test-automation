from pages.base_page import BasePage


class CartPage(BasePage):
    TITLE           = ".title"
    CART_ITEMS      = ".cart_item"
    ITEM_NAMES      = ".inventory_item_name"
    ITEM_PRICES     = ".inventory_item_price"
    REMOVE_BUTTONS  = "button[id^='remove']"
    CHECKOUT_BUTTON = "#checkout"
    CONTINUE_BUTTON = "#continue-shopping"

    def get_page_title(self) -> str:
        return self.page.inner_text(self.TITLE)

    def get_item_count(self) -> int:
        return self.page.locator(self.CART_ITEMS).count()

    def get_item_names(self) -> list[str]:
        return self.page.locator(self.ITEM_NAMES).all_inner_texts()

    def get_item_prices(self) -> list[float]:
        raw = self.page.locator(self.ITEM_PRICES).all_inner_texts()
        return [float(p.replace("$", "")) for p in raw]

    def remove_item(self, index: int = 0):
        self.page.locator(self.REMOVE_BUTTONS).nth(index).click()

    def proceed_to_checkout(self):
        self.page.click(self.CHECKOUT_BUTTON)

    def continue_shopping(self):
        self.page.click(self.CONTINUE_BUTTON)


class CheckoutPage(BasePage):
    FIRST_NAME   = "#first-name"
    LAST_NAME    = "#last-name"
    POSTAL_CODE  = "#postal-code"
    CONTINUE_BTN = "#continue"
    FINISH_BTN   = "#finish"
    ERROR_MSG    = "[data-test='error']"
    CONFIRM_TEXT = ".complete-header"
    SUMMARY_TOTAL = ".summary_total_label"

    def fill_info(self, first: str, last: str, postal: str):
        self.page.fill(self.FIRST_NAME, first)
        self.page.fill(self.LAST_NAME, last)
        self.page.fill(self.POSTAL_CODE, postal)

    def continue_checkout(self):
        self.page.click(self.CONTINUE_BTN)

    def finish_checkout(self):
        self.page.click(self.FINISH_BTN)

    def get_error(self) -> str:
        return self.page.inner_text(self.ERROR_MSG)

    def get_confirmation_text(self) -> str:
        return self.page.inner_text(self.CONFIRM_TEXT)

    def get_total(self) -> str:
        return self.page.inner_text(self.SUMMARY_TOTAL)
