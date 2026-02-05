## 2026-02-05 - Interactive Divs vs Semantic Buttons
**Learning:** The application uses `<div>` elements with `onclick` handlers for critical navigation (mobile toggle), rendering them inaccessible to keyboard and screen reader users.
**Action:** Replace such patterns with semantic `<button>` elements, ensuring `aria-label` and `aria-expanded` attributes are present and styling is reset to match design.
