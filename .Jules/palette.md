## 2026-10-27 - Mobile Nav Toggle Accessibility
**Learning:** Converting `div` toggles to `<button>` requires explicit CSS resets (border, background, padding) to match the original design, but provides huge a11y wins with `aria-expanded` and `aria-controls`.
**Action:** Always check for interactive `div`s and convert them to semantic buttons, ensuring visual regression testing with Playwright to catch default button styling issues.
