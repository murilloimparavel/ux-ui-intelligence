# Autosave, save, or undo

**Type:** decision matrix. **Owner:** `UXI-DEC-SAVE`. **Applies:** persistence and reversibility for edits. **Does not apply:** data durability guarantees; those must match the system contract.

| Signal | Favor explicit Save | Favor autosave | Favor undo/reversible action |
| --- | --- | --- | --- |
| User expects | A deliberate commit or review before applying. | Continuous low-risk edits with clear saved status. | Quick actions where immediate feedback matters and reversal is cheap. |
| Risk | High impact, multiple related fields, or external side effects. | Low-risk, frequent edits with reliable recovery. | Common mistakes can be reversed within a clear window. |
| System behavior | Draft/dirty state and conflict handling can be shown. | Saving, saved, error, offline, and conflict states are visible. | Undo restores the prior state and reports when it cannot. |

For all patterns, preserve work after recoverable failures and prevent duplicate submission. Do not present “saved” before durable confirmation from the system. Validate interruption, navigation, network loss, concurrent edits, and recovery.

## Contrastive cases

- A low-risk profile preference with reliable persistence may autosave and show a durable saved state; a multi-field tax filing should let the user review and submit deliberately.
- A reversible archive can apply immediately with undo; permanent deletion usually needs consequence clarity and possibly a confirmation/recovery strategy.
- A toggle that silently triggers an external purchase should not look like a casual autosaving preference.
- A Save button adds no value when every keystroke is already durable and users can see it. Autosave adds no value if the backend cannot preserve drafts or report failure truthfully.
