from pages.base_page import BasePage

class loginPage(BasePage):
    _PASSKEY_INPUT = "form-control form-control-lg border-2 pe-5"

    def navigate_to_login_page(self, url):
        self.page.goto(url)

    def login(self, passkey):
        self.page.fill(self._PASSKEY_INPUT, passkey)
        self.page.click("btn w-100 btn-sm fw-semibold text-white")

    def should_be_logged_in(self, role):
        expected_element = {
            "admin_administrasi":"h3:has-text('Overview')", 
            "admin_pertandingan":":text('TOURNAMENT')"
        }
        assert self.page.locator(expected_element[role]).is_visible()
        