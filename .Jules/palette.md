# Palette's Journal

## 2026-02-01 - Mobile Toggle Semantic Conversion
**Learning:** The mobile navigation toggle was originally a `div` with `onclick`. Converting it to a `<button>` required explicit CSS overrides (`background: none`, `border: none`, `padding: 0`) to preserve the design system's visual style while gaining keyboard accessibility.
**Action:** When refactoring interactive elements to semantic HTML, always check for and apply necessary CSS resets to match existing visual fidelity.
