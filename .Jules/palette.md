## 2024-10-24 - Semantic Buttons vs Clickable Divs
**Learning:** Interactive elements like mobile toggles are often implemented as `div`s with `onclick` handlers, rendering them inaccessible to keyboard users and screen readers.
**Action:** Always replace clickable `div`s with `<button>` elements, ensuring to reset default styles (border, background, padding) to maintain the visual design while gaining native accessibility benefits (focus, enter/space activation).
