## 2026-01-26 - [Accessibility Anti-Pattern: Div Buttons]
**Learning:** Found critical accessibility anti-pattern: interactive controls (mobile toggle) implemented as non-semantic `<div>` elements without keyboard support or ARIA labels.
**Action:** Default to converting such elements to `<button>` with CSS resets (`background: none; border: none; padding: 0`) and proper ARIA attributes (`aria-label`, `aria-controls`, `aria-expanded`).
