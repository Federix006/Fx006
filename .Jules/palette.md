## 2024-10-25 - [Mobile Navigation Accessibility]
**Learning:** Interactive elements like menu toggles often get implemented as `div`s for ease of styling, but this breaks keyboard and screen reader accessibility. The "Hamburger Menu" is a prime offender.
**Action:** Always use `<button>` for toggles, reset default styles (`background: none; border: none`), and ensure `aria-expanded` is toggled dynamically. Don't forget `:focus-visible` styles!
