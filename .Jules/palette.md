## 2026-02-04 - [Mobile Toggle Semantic Button]
**Learning:** Using `div` for interactive elements like mobile toggles breaks keyboard accessibility. Converting to semantic `<button>` automatically handles focus and keyboard activation, requiring only CSS resets and ARIA state management.
**Action:** Always verify interactive elements use semantic tags (`<button>`, `<a>`) or have `role`, `tabindex`, and key handlers. Prioritize semantic tags.
