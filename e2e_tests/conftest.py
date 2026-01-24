# Playwright config for e2e tests: Sets up browser, base URL, and fixtures.

import pytest
from playwright.sync_api import Playwright

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "viewport": {"width": 1280, "height": 720},
        "ignore_https_errors": True,  # For local dev
    }

@pytest.fixture(scope="function")
def page(browser):
    context = browser.new_context()
    page = context.new_page()
    yield page
    context.close()

@pytest.fixture(scope="session")
def base_url():
    return "http://localhost:8080"  # Frontend URL from Docker
