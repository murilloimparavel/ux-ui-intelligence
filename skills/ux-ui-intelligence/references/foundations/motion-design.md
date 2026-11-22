# Motion design

**Type:** foundation. **Owner:** `UXI-FND-MOTION`. **Applies:** motion that may improve feedback, orientation, focus, continuity, or understanding. **Does not apply:** adding animation as decoration without a task purpose.

Use this module when motion is requested or when it could improve feedback, orientation, focus, continuity, or understanding.

## Decide whether motion helps

Name the user-facing purpose before selecting an effect. Motion may confirm an action, show a spatial relationship, communicate state, preserve context, or explain a process. If it adds delay or distraction without improving understanding, leave the interface still.

Consider interaction frequency. Frequently used controls should respond immediately or with minimal motion. Reserve more elaborate choreography for infrequent, meaningful transitions. Users must not wait for decorative movement before continuing.

## Shape the movement

Choose the property, distance, origin, duration, and easing to fit the component, platform, and task. Prefer opacity and transform when they communicate the change without expensive layout work. Use springs when gesture momentum or interruption matters, not as a default flourish. Coordinate several elements only when their sequence communicates hierarchy or cause and effect; otherwise let related elements move together.

Motion must be interruptible when users can act again. Entry and exit should preserve spatial logic. Follow the project's existing motion tokens and animation library; avoid adding dependencies for small transitions.

Use duration and easing as implementation variables that depend on distance, component size, input modality, frequency, and system motion settings. A motion token is a starting constraint, not proof of perceived speed. Avoid animating layout-heavy properties when transform/opacity communicates the same relationship. Stagger only when sequence communicates grouping or cause/effect; repeated list entrance choreography can slow scanning.

Do not add a transition just because a state changes. Immediate state updates are preferable for high-frequency filter/search interactions when motion delays the result or changes spatial position unexpectedly. A brief state cue may help with destructive/success feedback if it does not delay the next action.

## Accessibility and performance

Respect `prefers-reduced-motion`. Remove nonessential travel, parallax, looping, and stagger while preserving state information and control. Use a still or restrained fade where suitable. Never rely on animation alone to communicate an essential status. Check focus and pointer behavior while motion is active, and profile costly or repeated effects on representative devices.

Respect platform-level reduce-motion settings and any product-specific motion control. Avoid flashing and continuous motion without a user need. For auto-updating data, explain changes without continuously moving the display; preserve the user's reading/focus position.

## Review checklist

- Is the purpose apparent?
- Does motion start promptly and finish before it becomes an obstacle?
- Can the user interrupt or reverse it?
- Does the sequence remain clear when triggered rapidly?
- Does reduced-motion mode preserve meaning and control?
- Does the implementation fit existing tokens, tools, and performance constraints?

Avoid universal timing numbers. Start with the product's motion system and validate perceived speed in context.

## Related

See [motion or stillness](../decisions/motion-or-stillness.md), [interaction and states](interaction-and-states.md), and [review interface](../workflows/review-interface.md).
