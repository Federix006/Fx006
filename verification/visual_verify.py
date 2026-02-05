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

        # Take screenshot of the header
        page.locator(".navbar").screenshot(path="verification/navbar_screenshot.png")
        print("Screenshot taken at verification/navbar_screenshot.png")

        browser.close()

if __name__ == "__main__":
    verify()
