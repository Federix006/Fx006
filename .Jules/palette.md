## 2024-05-22 - Mobile Navigation Accessibility
**Learning:** Converting `div` toggles to semantic `<button>` elements requires explicit CSS resets (`background: none; border: none; padding: 0`) to avoid breaking the design system's visual layout.
**Action:** When refactoring interactive elements for accessibility, always pair semantic HTML changes with CSS resets and verify the visual state remains unchanged.

## 2024-05-22 - Dynamic ARIA States
**Learning:** Screen readers rely on `aria-expanded` to communicate menu state. Static `aria-label` is not enough; the JavaScript handler must actively toggle this attribute.
**Action:** Ensure all toggle functions (`toggleMenu`, etc.) update the `aria-expanded` attribute in sync with the visual class changes.
