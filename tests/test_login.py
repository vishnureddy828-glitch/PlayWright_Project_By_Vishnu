"""
Example test suite demonstrating the framework's conventions:
- Tests read like plain-language scenarios
- All selectors/interactions live in the page object, not here
- Markers let you run subsets (e.g. `pytest -m smoke`)
"""
import pytest

from config.config import config
from pages.login_page import LoginPage


@pytest.mark.smoke
def test_successful_login(login_page: LoginPage):
    login_page.open()
    login_page.login(config.USERNAME, config.PASSWORD)
    login_page.assert_url_contains("inventory.html")


@pytest.mark.regression
def test_login_with_invalid_credentials(login_page: LoginPage):
    login_page.open()
    login_page.login("invalid_user", "wrong_password")

    error_text = login_page.get_error_message()
    assert "do not match" in error_text.lower() or "epic sadface" in error_text.lower()


@pytest.mark.regression
def test_login_with_empty_credentials(login_page: LoginPage):
    login_page.open()
    login_page.login("", "")

    error_text = login_page.get_error_message()
    assert "required" in error_text.lower()
