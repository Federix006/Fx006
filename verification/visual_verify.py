import os
from playwright.sync_api import sync_playwright, expect

def run_verification():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()

        # Set viewport to mobile to make the toggle visible
        page.set_viewport_size({"width": 375, "height": 812})

        # Load local file
        file_path = os.path.abspath("index.html")
        page.goto(f"file://{file_path}")

        # Wait for loader to disappear
        page.wait_for_timeout(2000)

        toggle = page.locator("#mobile-toggle")

        # Check ARIA
        expect(toggle).to_have_attribute("aria-label", "Toggle navigation menu")
        expect(toggle).to_have_attribute("aria-expanded", "false")

        # Screenshot Collapsed
        page.screenshot(path="verification/mobile_menu_collapsed.png")
        print("📸 Screenshot taken: mobile_menu_collapsed.png")

        # Interact
        toggle.click()

        # Check ARIA updated
        expect(toggle).to_have_attribute("aria-expanded", "true")

        # Screenshot Expanded
        page.screenshot(path="verification/mobile_menu_expanded.png")
        print("📸 Screenshot taken: mobile_menu_expanded.png")

        browser.close()

if __name__ == "__main__":
    run_verification()
