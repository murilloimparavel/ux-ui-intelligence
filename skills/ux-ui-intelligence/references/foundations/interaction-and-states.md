# Interaction design and states

**Type:** foundation. **Owner:** `UXI-FND-INTERACTION`. **Applies:** control behavior, system feedback, errors, confirmation, reversibility, state design. **Does not apply:** choosing a component family without considering the task.

Use this module for control behavior, feedback, input, errors, confirmation, reversibility, and microinteractions.

## Specify the interaction

For each important action, identify the trigger, preconditions, immediate feedback, resulting state, and next available action. Make the mapping between a control and its outcome understandable. Keep labels and units near the controls they describe. Communicate validation and errors at the point of action, with a useful recovery path.

Prevent avoidable errors through clear constraints, safe defaults, and inline guidance. Do not add repeated confirmations to compensate for unclear design when an undo, preview, or reversible action can preserve user control.

### Interaction principles in use

- **Signifiers and affordances:** make possible actions perceivable; do not rely on hover or icon convention alone for unfamiliar/high-risk actions.
- **Mapping and feedback:** keep a control's scope and result predictable; report whether asynchronous work is queued, complete, or failed.
- **Constraints and validation:** prevent invalid states when constraints are clear, while supporting legitimate exceptions and correction.
- **Direct manipulation:** use when objects and actions can remain visible and reversible; avoid simulated direct manipulation if precision, scale, or accessibility suffers.
- **Modes:** make the active mode visible and easy to exit; avoid hidden mode switches with broad side effects.
- **Progressive disclosure:** defer optional complexity until relevant; keep essential settings and consequences discoverable.
- **Undo and reversibility:** favor when reversal is safe and truthful; do not promise undo for external or irreversible effects that cannot actually be reversed.

Treat these as questions, not named-law compliance. Prefer removing an unnecessary option, confirmation, or notification over adding a compensating help layer when the task remains clear and safe.

## Feedback and status

Confirm that an action registered. For asynchronous work, distinguish queued, processing, complete, and failed states when those differences matter. Keep status announcements accessible. Do not make success depend on color, motion, or a transient toast alone when the user needs a persistent record.

For forms, preserve user-entered data after recoverable errors. Explain the problem and the correction. Use progressive disclosure when it reduces irrelevant choices, but keep essential options discoverable.

## Interaction quality pass

Check keyboard and pointer operation, focus entry and return, repeated activation, cancellation, interruption, validation, and recovery. On touch devices, ensure targets and gestures are discoverable and do not conflict with platform navigation. Do not make hover the only way to reveal an action.

Motion can support feedback or continuity, but read [motion design](motion-design.md) before choosing an animation.

## Related

See [navigation and overlays](../components/navigation-and-overlays.md), [forms, settings, and permissions](../components/forms-settings-and-permissions.md), and [review interface](../workflows/review-interface.md).
