## 2026-01-12 - Semantic Buttons vs Divs
**Learning:** Replacing clickable `div` elements with semantic `<button>` tags significantly improves accessibility by providing native keyboard support and screen reader roles, but requires careful CSS resetting (border, background, padding) to maintain the original visual design.
**Action:** When refactoring legacy interactions, always check for missing keyboard listeners (Enter/Space) on divs or upgrade them to buttons with CSS resets.
