## 2024-05-22 - Mobile Navigation Accessibility
**Learning:** Mobile toggles implemented as `<div>` elements are invisible to screen readers and keyboard users, creating a significant barrier to entry.
**Action:** Always use `<button>` for interactive toggles, ensuring `aria-label`, `aria-expanded`, and `aria-controls` are present to communicate state and purpose.
