"""Shared browser setup.

The tests drive the live site, so they check what a visitor actually gets
rather than a copy of the logic. Playwright uses the Chrome already on the
machine, so no browser download is needed.
"""

import os
import pathlib

import pytest
from playwright.sync_api import sync_playwright

BASE_URL = os.environ.get("BASE_URL", "https://financetact.com")
CHROME = os.environ.get("CHROME_PATH", "/usr/bin/google-chrome")


@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=CHROME, args=["--no-sandbox"])
        yield browser
        browser.close()


@pytest.fixture()
def page(browser):
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    yield page
    page.close()


def open_page(page, path):
    """Load a page and wait for its scripts to settle."""
    page.goto(BASE_URL + path, wait_until="networkidle")
    return page


def fill(page, selector, value):
    """Type into a field the way a person would, so the page recalculates."""
    el = page.locator(selector)
    el.fill(str(value))
    el.dispatch_event("input")
    el.dispatch_event("change")


def choose(page, selector, value):
    """Pick an option from a dropdown, then let the page recalculate."""
    page.locator(selector).select_option(str(value))
    page.locator(selector).dispatch_event("change")


def money(text):
    """'$1,020.00' -> 1020.0, so a test can compare numbers not strings."""
    cleaned = text.replace("$", "").replace(",", "").strip()
    return float(cleaned)
