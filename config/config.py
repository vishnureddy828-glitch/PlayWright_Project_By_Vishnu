"""
Central configuration for the framework.
Values can be overridden via environment variables or a .env file,
which makes it easy to point the same suite at different environments
(local, staging, prod) without touching code.
"""
import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Config:
    BASE_URL: str = os.getenv("BASE_URL", "https://www.saucedemo.com")
    HEADLESS: bool = os.getenv("HEADLESS", "true").lower() == "true"
    BROWSER: str = os.getenv("BROWSER", "chromium")  # chromium | firefox | webkit
    SLOW_MO: int = int(os.getenv("SLOW_MO", "0"))
    DEFAULT_TIMEOUT: int = int(os.getenv("DEFAULT_TIMEOUT", "10000"))  # ms
    VIEWPORT_WIDTH: int = int(os.getenv("VIEWPORT_WIDTH", "1440"))
    VIEWPORT_HEIGHT: int = int(os.getenv("VIEWPORT_HEIGHT", "900"))

    # Example credentials (never hardcode real secrets — use env vars / CI secrets)
    USERNAME: str = os.getenv("TEST_USERNAME", "standard_user")
    PASSWORD: str = os.getenv("TEST_PASSWORD", "secret_sauce")


config = Config()
