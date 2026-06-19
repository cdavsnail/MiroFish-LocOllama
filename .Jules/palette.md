## 2024-05-17 - Keyboard Accessibility for Custom Dropzones
**Learning:** Custom file dropzones built with `div` elements often lack inherent keyboard interactivity and focus visibility in Vue/HTML.
**Action:** Always add `role="button"`, `tabindex="0"`, appropriate `aria-label`, and keyboard event handlers (`@keydown.enter`, `@keydown.space.prevent`) to custom dropzones to ensure they are accessible via keyboard navigation. Include `:focus-visible` styles to indicate focus state.

## 2024-05-17 - Accessibility for Icon-only Buttons
**Learning:** Icon-only buttons lack descriptive text, making them difficult to understand for screen reader users and those navigating by keyboard if focus styles are inadequate.
**Action:** Ensure icon-only buttons always have a descriptive `aria-label` attribute and clear `:focus-visible` styling (like outlines or underline) to indicate interaction capability and focus.

## 2024-05-17 - Keyboard Accessibility for History/Project Cards
**Learning:** Custom card elements (like history or project cards) built with `div` tags lack native keyboard interactions, preventing users from accessing their modal dialogs via keyboard.
**Action:** Always add `role="button"`, `tabindex="0"`, a dynamic descriptive `:aria-label` (e.g., using the project title), and keyboard event handlers (`@keydown.enter`, `@keydown.space.prevent`) to custom interactive cards. Include `:focus-visible` styles (e.g. `outline: 2px solid #2563EB`) to clearly indicate focus state to keyboard users.

## 2024-06-25 - Accessibility for Conditional Custom Toggles
**Learning:** Custom toggle buttons (like collapsable cards) often lack `aria-expanded` state bindings and descriptive `aria-label`s for their icon-only states, hiding their context and state from screen readers.
**Action:** Always bind `:aria-expanded="[boolean_state]"` to toggle buttons, ensure they have descriptive `aria-label`s, and set `aria-hidden="true"` on their purely decorative SVG icons.
