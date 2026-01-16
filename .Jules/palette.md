## 2024-10-24 - Semantic Buttons for Toggles
**Learning:** When converting interactive `div` elements to semantic `<button>` tags, explicit CSS resets (`background: none; border: none; padding: 0`) are mandatory. Default user agent styles for buttons often introduce unwanted borders and backgrounds that break existing custom designs.
**Action:** Always include a CSS reset block for any new semantic button that replaces a custom styled div.
