## 2024-10-24 - Accessibility in Custom Mobile Toggles
**Learning:** Custom interactive elements (like mobile menu toggles) implemented as `div`s with `onclick` handlers are invisible to screen readers and lack keyboard support.
**Action:** Convert these to semantic `<button>` elements, ensure they have `aria-label` and `aria-controls`, and manage `aria-expanded` state via JavaScript. Add CSS resets to maintain the original design while gaining native button behavior.
