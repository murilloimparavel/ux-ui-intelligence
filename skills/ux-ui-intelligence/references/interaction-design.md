# Interaction design

Use this module for control behavior, feedback, input, errors, confirmation, reversibility, and microinteractions.

## Specify the interaction

For each important action, identify the trigger, preconditions, immediate feedback, resulting state, and next available action. Make the mapping between a control and its outcome understandable. Keep labels and units near the controls they describe. Communicate validation and errors at the point of action, with a useful recovery path.

Prevent avoidable errors through clear constraints, safe defaults, and inline guidance. Do not add repeated confirmations to compensate for unclear design when an undo, preview, or reversible action can preserve user control.

## Feedback and status

Confirm that an action registered. For asynchronous work, distinguish queued, processing, complete, and failed states when those differences matter. Keep status announcements accessible. Do not make success depend on color, motion, or a transient toast alone when the user needs a persistent record.

For forms, preserve user-entered data after recoverable errors. Explain the problem and the correction. Use progressive disclosure when it reduces irrelevant choices, but keep essential options discoverable.

## Interaction quality pass

Check keyboard and pointer operation, focus entry and return, repeated activation, cancellation, interruption, validation, and recovery. On touch devices, ensure targets and gestures are discoverable and do not conflict with platform navigation. Do not make hover the only way to reveal an action.

Motion can support feedback or continuity, but read [Motion design](motion-design.md) before choosing an animation.
