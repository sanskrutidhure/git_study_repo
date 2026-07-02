import re
from playwright.sync_api import Playwright, sync_playwright, expect


def run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://duckduckgo.com/")
    page.get_by_role("combobox", name="Search with DuckDuckGo").fill("nptl")
    page.get_by_role("combobox", name="Search with DuckDuckGo").press("Enter")
    page.get_by_role("link", name="Swayam - Nptel").click()
    page.get_by_text("A Basic Course in Number").click()

    # ---------------------
    context.close()
    browser.close()


with sync_playwright() as playwright:
    run(playwright)
