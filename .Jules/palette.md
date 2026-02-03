## 2026-02-03 - Semantic Mobile Toggle Conversion
**Learning:** Converting interactive `div` elements to semantic `<button>` tags significantly improves accessibility for keyboard and screen reader users, but requires explicit CSS resets (background, border, padding) to match the existing design system without visual regression.
**Action:** When refactoring interactive elements for accessibility, always pair semantic HTML changes with CSS resets and JS state management (aria-expanded) to ensure a seamless and accessible user experience.
