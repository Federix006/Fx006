## 2026-01-13 - Semantic Button Refactor
**Learning:** Divs used as buttons are a common anti-pattern that breaks keyboard navigation and screen reader support. Converting them requires careful CSS resetting (`background: none; border: none; padding: 0`) to maintain design fidelity while gaining native accessibility features.
**Action:** When identifying `onclick` handlers on `div` or `span` elements, systematically refactor to `<button>` tags, apply CSS resets, and ensure `aria-label` and focus styles are added.
