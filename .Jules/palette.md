## 2026-01-28 - Semantic Mobile Toggles
**Learning:** Using `div` for interactive elements like mobile toggles often stems from avoiding default button styles, but it sacrifices keyboard accessibility and screen reader support. Resetting button styles (`background: none; border: none; padding: 0`) is a low-cost way to gain native accessibility.
**Action:** Always default to `<button>` for toggles and apply a CSS reset class immediately. Ensure `aria-expanded` and `aria-controls` are paired with the JS toggle logic.
