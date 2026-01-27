## 2026-01-27 - Semantic Button Conversion
**Learning:** Found critical interaction elements (mobile toggle) built as `<div>`s, breaking accessibility. Converting to `<button>` requires explicit CSS resets (`background: none; border: none; padding: 0`) to match design system visuals.
**Action:** When auditing interactive elements, prioritize converting `<div>` handlers to semantic `<button>` elements with proper ARIA attributes and `:focus-visible` styles.
