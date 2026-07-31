from pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME_INPUT = "#user-name"
    PASSWORD_INPUT = "#password"
    LOGIN_BUTTON   = "#login-button"
    ERROR_MESSAGE  = "[data-test='error']"

    def login(self, username: str, password: str):
        self.page.fill(self.USERNAME_INPUT, username)
        self.page.fill(self.PASSWORD_INPUT, password)
        self.page.click(self.LOGIN_BUTTON)

    def login_and_wait_for_inventory(self, username: str, password: str):
        """Use this when you expect the login to succeed."""
        self.login(username, password)
        self.page.wait_for_url("**/inventory.html")

    def get_error_message(self) -> str:
        return self.page.inner_text(self.ERROR_MESSAGE)

    def is_error_visible(self) -> bool:
        return self.page.is_visible(self.ERROR_MESSAGE)

    def clear_inputs(self):
        self.page.fill(self.USERNAME_INPUT, "")
        self.page.fill(self.PASSWORD_INPUT, "")