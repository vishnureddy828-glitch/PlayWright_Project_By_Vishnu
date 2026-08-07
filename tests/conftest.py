"""
Shared pytest fixtures. pytest-playwright already provides the base
`page`/`browser`/`context` fixtures; here we layer on framework-specific
config (viewport, headless mode) and page-object fixtures, plus automatic
screenshot-on-failure for easier debugging.
"""
import os

import pytest
from playwright.sync_api import Browser, BrowserContext, Page

from config.config import config
from pages.login_page import LoginPage


# --- Browser / context configuration ------------------------------------
@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "viewport": {
            "width": config.VIEWPORT_WIDTH,
            "height": config.VIEWPORT_HEIGHT,
        },
    }


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    return {
        **browser_type_launch_args,
        "headless": config.HEADLESS,
        "slow_mo": config.SLOW_MO,
    }


# --- Page object fixtures -------------------------------------------------
@pytest.fixture
def login_page(page: Page) -> LoginPage:
    return LoginPage(page)


# --- Automatic screenshot on failure --------------------------------------
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        page: Page = item.funcargs.get("page")
        if page:
            os.makedirs("reports/screenshots", exist_ok=True)
            safe_name = item.nodeid.replace("/", "_").replace("::", "-")
            page.screenshot(path=f"reports/screenshots/{safe_name}.png", full_page=True)
