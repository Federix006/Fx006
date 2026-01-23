## 2026-01-23 - Semantic Button Migration
**Learning:** Converting interactive divs to buttons in this codebase requires explicit CSS resets (background: none; border: none; padding: 0) as the design system lacks a utility class for 'unstyled' buttons.
**Action:** When refactoring interactive elements, always pair HTML changes with a `button.class-name` CSS reset block to maintain visual fidelity.
