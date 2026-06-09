## 2025-06-09 - Accessible Icon-only Toggle Buttons
**Learning:** Icon-only toggle buttons using Vue reactivity (like `showToolsDetail` and `showFullProfile` in the Interaction panel) can leave screen reader users completely unaware of the panel's current expanded state. Standard `aria-label` alone is insufficient for toggle buttons.
**Action:** When implementing icon-only buttons that toggle UI panels, always pair a translated `aria-label` with dynamic `aria-expanded` attributes bound to the same reactivity state (e.g., `:aria-expanded="showToolsDetail"`).
