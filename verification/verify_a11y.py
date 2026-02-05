import sys
from playwright.sync_api import sync_playwright

def verify():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        # Use mobile viewport
        page = browser.new_page(viewport={"width": 375, "height": 812})
        page.goto("file:///app/index.html")

        try:
            page.wait_for_selector("#loader", state="hidden", timeout=5000)
        except:
            print("Loader did not disappear in time")

        toggle = page.locator("#mobile-toggle")

        # Check tag name
        tag_name = toggle.evaluate("element => element.tagName.toLowerCase()")
        if tag_name != "button":
            print(f"FAILURE: Tag is {tag_name}, expected button")
            sys.exit(1)

        # Check initial state
        initial_expanded = toggle.get_attribute("aria-expanded")
        print(f"Initial expanded: {initial_expanded}")
        if initial_expanded != "false":
            print("FAILURE: Initial aria-expanded should be 'false'")
            sys.exit(1)

        # Click to toggle
        toggle.click()

        # Check toggled state
        toggled_expanded = toggle.get_attribute("aria-expanded")
        print(f"Toggled expanded: {toggled_expanded}")
        if toggled_expanded != "true":
             print("FAILURE: Toggled aria-expanded should be 'true'")
             sys.exit(1)

        # Click to close
        toggle.click()

        # Check closed state
        closed_expanded = toggle.get_attribute("aria-expanded")
        print(f"Closed expanded: {closed_expanded}")
        if closed_expanded != "false":
             print("FAILURE: Closed aria-expanded should be 'false'")
             sys.exit(1)

        print("ALL INTERACTION CHECKS PASSED")
        browser.close()

if __name__ == "__main__":
    verify()
