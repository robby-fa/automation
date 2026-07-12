from data.digiscore.data import login_role
from tests.digiscore.confest import config
from tests.digiscore.test_ui.confest import login_page

class TestLogin:
    def test_login_success(self, login_page, config):
        # navigate to login page
        login_page.navigate_to_login_page(config["web_url"])

        # check role to login
        if login_role == "admin administrasi":
            user = config["users"]["admin_administrasi"]
            (login_page.login(user.passkey).should_be_logged_in(user.role))
            
        elif login_role == "admin pertandingan":
            user = config["users"]["admin_pertandingan"]
            (login_page.login(user.passkey).should_be_logged_in(user.role))

