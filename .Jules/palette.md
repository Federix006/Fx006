## 2024-05-23 - Interactive Element Semantics
**Learning:** Replacing non-semantic `div` or `span` "buttons" with native `<button>` elements requires explicit CSS resets (`background: none; border: none; padding: 0`) to avoid browser-default styling that breaks the design system. However, the accessibility win (native keyboard support, focus handling) is massive.
**Action:** When refactoring legacy UI components, always create a "reset" utility class or apply reset styles directly to the component class before checking visual parity.
