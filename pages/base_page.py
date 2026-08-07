"""
BasePage centralizes common Playwright actions (click, fill, wait, etc.)
so individual page objects stay thin and declarative. Every page object
in the framework should inherit from this class.
"""
from __future__ import annotations

import re

from playwright.sync_api import Page, expect

from config.config import config
from utils.logger import get_logger

logger = get_logger(__name__)


class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.page.set_default_timeout(config.DEFAULT_TIMEOUT)

    # --- Navigation -----------------------------------------------------
    def goto(self, path: str = "") -> None:
        url = f"{config.BASE_URL}{path}"
        logger.info(f"Navigating to {url}")
        self.page.goto(url)

    # --- Element actions --------------------------------------------------
    def click(self, selector: str) -> None:
        logger.info(f"Clicking: {selector}")
        self.page.locator(selector).click()

    def fill(self, selector: str, text: str) -> None:
        logger.info(f"Filling: {selector}")
        locator = self.page.locator(selector)
        locator.fill(text)

    def get_text(self, selector: str) -> str:
        return self.page.locator(selector).inner_text()

    def is_visible(self, selector: str) -> bool:
        return self.page.locator(selector).is_visible()

    # --- Assertions (wrapping Playwright's auto-retrying expect) --------
    def assert_visible(self, selector: str) -> None:
        expect(self.page.locator(selector)).to_be_visible()

    def assert_text(self, selector: str, expected: str) -> None:
        expect(self.page.locator(selector)).to_have_text(expected)

    def assert_url_contains(self, fragment: str) -> None:
        expect(self.page).to_have_url(re.compile(re.escape(fragment)))

    # --- Utilities --------------------------------------------------------
    def screenshot(self, name: str) -> None:
        self.page.screenshot(path=f"reports/screenshots/{name}.png", full_page=True)
