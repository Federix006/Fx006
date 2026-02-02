import os
import sys
from playwright.sync_api import sync_playwright, expect

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={'width': 375, 'height': 812})

        file_path = os.path.abspath("index.html")
        page.goto(f"file://{file_path}")

        # Wait for loader
        print("Waiting for loader...")
        page.wait_for_timeout(2000)

        # 1. Initial State
        print("Taking initial screenshot...")
        page.screenshot(path="verification/mobile_menu_closed.png")

        # 2. Focus State
        print("Focusing toggle and taking screenshot...")
        toggle = page.locator("#mobile-toggle")
        toggle.focus()
        page.wait_for_timeout(500) # Wait for styles
        page.screenshot(path="verification/mobile_menu_focus.png")

        # 3. Open State
        print("Opening menu and taking screenshot...")
        toggle.click()
        page.wait_for_timeout(500) # Wait for animation
        page.screenshot(path="verification/mobile_menu_open.png")

        browser.close()
        print("Screenshots saved.")

if __name__ == "__main__":
    main()
