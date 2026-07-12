import pytest
from pages.digiscore.login_page import loginPage
from digiscore.confest import config

@pytest.fixture
def login_page(page):
    return loginPage(page)
