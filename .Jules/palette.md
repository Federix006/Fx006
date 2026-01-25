# Palette's Journal

## 2026-01-25 - Semantic Mobile Toggles
**Learning:** Using `<div>` for interactive elements like mobile menu toggles creates a barrier for keyboard and screen reader users, as they lack native focus states and semantic meaning.
**Action:** Always replace `<div>` toggles with `<button>` elements, reset their default CSS styles (border/background), and explicitly manage `aria-expanded` and `aria-controls` attributes for full accessibility.
