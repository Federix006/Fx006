import time
from playwright.sync_api import sync_playwright, expect

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        # Use a mobile viewport
        context = browser.new_context(viewport={"width": 375, "height": 812})
        page = context.new_page()

        # Load the page
        page.goto("file:///app/index.html")

        # Wait for loader to disappear
        loader = page.locator("#loader")
        loader.wait_for(state="hidden", timeout=5000)

        # Locate the mobile toggle
        toggle = page.locator("#mobile-toggle")

        # Expect it to be visible
        try:
            expect(toggle).to_be_visible()
            print("Toggle is visible")
        except Exception as e:
            print(f"FAILURE: Toggle not visible: {e}")
            browser.close()
            return

        # Check semantics
        tag_name = toggle.evaluate("el => el.tagName.toLowerCase()")
        if tag_name != "button":
            print(f"FAILURE: Toggle is a '{tag_name}', expected 'button'")
        else:
            print("SUCCESS: Toggle is a <button>")

        # Check ARIA label
        label = toggle.get_attribute("aria-label")
        if label != "Toggle navigation menu":
            print(f"FAILURE: aria-label is '{label}', expected 'Toggle navigation menu'")
        else:
            print("SUCCESS: aria-label is correct")

        # Check aria-controls
        controls = toggle.get_attribute("aria-controls")
        if controls != "nav-links":
            print(f"FAILURE: aria-controls is '{controls}', expected 'nav-links'")
        else:
            print("SUCCESS: aria-controls is correct")

        # Check aria-expanded initial state
        expanded = toggle.get_attribute("aria-expanded")
        if expanded != "false":
            print(f"FAILURE: aria-expanded is '{expanded}', expected 'false'")
        else:
            print("SUCCESS: aria-expanded is initially 'false'")

        # Click to toggle
        toggle.click()

        # Small wait for JS/CSS transition
        page.wait_for_timeout(1000)

        # Check aria-expanded after click
        expanded_after = toggle.get_attribute("aria-expanded")
        if expanded_after != "true":
             print(f"FAILURE: aria-expanded is '{expanded_after}' after click, expected 'true'")
        else:
            print("SUCCESS: aria-expanded updated to 'true'")

        # Check nav links visibility
        nav_links = page.locator("#nav-links")
        if "active" in nav_links.get_attribute("class"):
             print("SUCCESS: Nav links have 'active' class")
        else:
             print("FAILURE: Nav links do not have 'active' class")

        # Take screenshot
        page.screenshot(path="verification/mobile_nav_screenshot.png")
        print("Screenshot saved to verification/mobile_nav_screenshot.png")

        browser.close()

if __name__ == "__main__":
    run()
