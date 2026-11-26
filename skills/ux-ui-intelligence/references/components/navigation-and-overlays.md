# Navigation and overlays

**Type:** component family. **Owner:** `UXI-COMP-NAV`. **Applies:** moving among product areas and presenting temporary focused tasks. **Does not apply:** platform-level navigation constraints outside the product's control.

## Navigation

Use labels that match user vocabulary and distinguish destinations from actions. Show current location and preserve meaningful context when users enter a detail view. Keep hierarchy shallow enough to scan; when a destination is hard to find, test labels and grouping rather than adding another menu level by default.

## Overlay choice

Use a menu for a short set of immediate commands, a popover for contextual lightweight controls, a dialog for a focused decision that must be resolved before continuing, and a drawer for a secondary task that benefits from retaining page context. Use a full page when the task is complex, needs a stable URL, or benefits from more space. Consult [modal, drawer, or page](../decisions/modal-drawer-page.md) before selecting a pattern.

## States and accessibility

Provide clear opening trigger, accessible name, focus entry, keyboard behavior, dismissal, and focus return. Escape should dismiss a dismissible temporary surface; clicking outside must not be the only exit. Do not trap focus in a nonmodal surface. A modal must prevent interaction with background content and communicate its title/instructions. Ensure nested layers have a predictable close order and do not cover required validation or status.

For a modal dialog, move focus into the dialog, keep Tab/Shift+Tab within it, provide a visible close/cancel action, and return focus to the trigger or the next logical workflow target when the dialog closes. Set modal semantics only when the background is actually inert for pointer and keyboard users. Choose initial focus based on content: for long/structured content, focus a static heading or introduction; for irreversible actions, a least-destructive control may be appropriate. Do not announce a long structured dialog as one undifferentiated description.

## Responsive and validation

Menus and drawers must work with touch, zoom, and narrow viewports without clipping. If an overlay becomes a full-screen task on mobile, preserve a clear back/close action and entered state. Validate keyboard-only completion, screen-reader name/role/state, focus return, and long content.

## Contrastive scenarios and checks

Use these contrasts to decide behavior from the task and interaction model. They are examples for review, not a role checklist; choose semantics that match the actual control and do not add ARIA roles solely because a surface looks like a menu or dialog.

- **Ordinary links vs. command launcher:** A site header opens links to “Projects,” “Reports,” and “Settings.” Keep them as links with normal Tab navigation and browser link behavior. A separate “Actions” trigger offers “Duplicate project” and “Archive project” for the current project. Treat these as commands with a clear object context and a keyboard model appropriate to a command menu. If the launcher searches across many commands, make its scope and results understandable, keep essential actions reachable elsewhere, and confirm consequential actions. Verify that Tab reaches the links in order, Enter follows a link, and the command surface can be opened, navigated, activated, escaped, and reopened without losing the user's place.
- **Nonmodal popover vs. modal dialog:** A filter popover lets the user adjust a view while keeping the page available. Focus may move into it, but background controls remain operable and focus must not become hidden behind it; Escape or an explicit close returns to the trigger or the next logical target. A “Delete workspace?” decision blocks the workflow until resolved: move focus into the dialog, constrain keyboard interaction to it while open, offer clear cancel/close controls, and restore focus sensibly when it closes. Use `aria-modal="true"` only when the dialog actually prevents interaction with all other content and visually obscures that outside content, as described by the APG. The attribute communicates modality to assistive technology; it does not create the interaction block or visual obscuring, which must be implemented and verified separately. Verify both with keyboard-only use, including attempting to reach background controls while the dialog is open.
- **Focus and recovery under interruption:** Open an overlay from a row action, move through its controls, then dismiss with Escape and with its visible close action. Check that focus returns to the invoking control when it still exists; if the invoking row was removed or the workflow advanced, focus a sensible surviving target and announce any relevant status. Repeat after validation errors, an asynchronous update, and a viewport change so focus is not lost to a removed or obscured element.
- **Semantics and keyboard behavior:** Inspect the accessibility tree and test with a screen reader to confirm the trigger's accessible name and expanded state, the surface's purpose, and the names and states of its controls. Verify Tab/Shift+Tab, Enter/Space, Escape, arrow keys where the chosen pattern calls for them, visible focus, and predictable close order for nested surfaces. Do not require arrow-key movement for ordinary links; do not infer that every popup requires `role="menu"` or `role="dialog"`.

As one bounded evidence point, Chiou et al. studied automated detection of dialog-related keyboard navigation failures in web applications. This supports checking dialog keyboard paths directly, but it is not evidence that every dialog fails or a general estimate of accessibility across interfaces ([ICSE 2023 paper](https://conf.researchr.org/details/icse-2023/icse-2023-technical-track/162/Detecting-Dialog-Related-Keyboard-Navigation-Failures-in-Web-Applications)).

## Related

See [interaction and states](../foundations/interaction-and-states.md), [modal, drawer, or page](../decisions/modal-drawer-page.md), and [review interface](../workflows/review-interface.md).
