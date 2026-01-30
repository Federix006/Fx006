## 2026-01-30 - Interactive Elements Must Be Buttons
**Learning:** Custom mobile menu toggles implemented as `div`s are inaccessible to keyboard users and screen readers. They lack focusability and state communication.
**Action:** Always use `<button>` for interactive toggles and include `aria-expanded` and `aria-controls` attributes, updating `aria-expanded` via JavaScript.
