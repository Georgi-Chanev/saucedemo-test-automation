class BasePage:
    def __init__(self, page):
        self.page = page

    def get_title(self):
        return self.page.title()

    def get_url(self):
        return self.page.url

    def wait_for_url(self, url_fragment):
        self.page.wait_for_url(f"**{url_fragment}**")
