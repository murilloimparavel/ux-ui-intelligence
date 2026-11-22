# Feedback, notifications, and onboarding

**Type:** component family. **Owner:** `UXI-COMP-FEEDBACK`. **Applies:** communicating system status, outcomes, attention needs, and first-use guidance. **Does not apply:** adding banners, tours, or badges without a user decision they support.

## Choose the pattern

| Pattern | Definition / task | Use when | Avoid / alternative |
| --- | --- | --- | --- |
| Inline status | Message adjacent to affected content/control. | State or correction is local. | Don't move a local field error into a global toast. |
| Error summary | Page-level linked list of validation errors plus field messages. | Long or multi-field form needs a way to locate errors. | For one nearby error, keep clear field-level error; GOV.UK service guidance uses summary plus field errors for validation. |
| Toast/snackbar | Brief transient status, often nonblocking. | Confirmation is low-risk, recoverable, and no immediate response is needed. | Avoid for critical errors, irreversible outcomes, or status users may miss; use persistent inline/banner/page state. |
| Notification banner | Persistent page/service-level message. | Users need relevant context that is not the current control's inline state. | Don't use for validation; avoid multiple competing banners or repeated low-value alerts. |
| Confirmation page/state | Stable completion state after a journey or important action. | The user completed a task and needs durable confirmation or next steps. | Avoid substituting a transient toast for a meaningful completion record. |
| Progress/status | Indicates queued, running, complete, failed, or indeterminate work. | Work takes long enough to affect expectation or next action. | Don't invent percentages when progress cannot be measured. |
| Empty state | Explains no content/result and suggests an appropriate next action. | First-use, filtered-empty, or genuinely empty state. | Don't add a large illustration/tutorial if a concise message suffices. |
| Onboarding | Just-in-time instructions, checklist, sample, coach mark, tour, or staged setup. | A task has prerequisites users cannot infer and the guidance helps them complete it. | Do not add an obligatory tour for familiar or self-evident tasks; prefer in-context help, defaults, examples, or no extra layer. |

## Attention, timing, and access

Choose live-region behavior based on urgency and whether focus should move. An alert is assertive and should be reserved for urgent information; frequent assertive alerts interrupt. A status can be announced without moving focus when the user can continue. Do not assume `role="alert"` is the right solution for every toast/banner. Ensure the message stays available long enough, can be revisited if consequential, and does not obscure keyboard focus (WCAG 2.2 focus-not-obscured).

Distinguish success, warning, error, neutral information, and progress through words/icons/structure, not color alone. Persistent notification surfaces should not cover focused controls at supported viewports or zoom. Provide dismissal only when dismissal is safe, and don't make required information disappear before use.

## Performance and states

Use persistent inline state for durable facts, transient feedback for ephemeral acknowledgement. Avoid repeatedly re-rendering or announcing the same status during polling. For asynchronous tasks show transition and recovery, preserve the task context, and make retry safe/idempotent where possible. Include loading, delayed response, duplicate event, stale status, error, retry, offline, dismissed, and permission cases as relevant.

## Example and validation

Example: after changing a list filter, update result count inline or in a polite status region; if none match, keep filters visible and offer reset. For a service-wide outage, a page banner may be appropriate. After an application submission, use a stable confirmation state with reference/next step. Validate that users notice and understand the message, keyboard focus remains visible, assistive tech announces it once, and recovery works. Collect missed-message and unnecessary interruption evidence rather than assuming visibility from placement.

**Related:** [interaction and states](../foundations/interaction-and-states.md), [collaboration and universal states](collaboration-and-universal-states.md), [review interface](../workflows/review-interface.md).
