# Motion design

Use this module when motion is requested or when it could improve feedback, orientation, focus, continuity, or understanding.

## Decide whether motion helps

Name the user-facing purpose before selecting an effect. Motion may confirm an action, show a spatial relationship, communicate state, preserve context, or explain a process. If it adds delay or distraction without improving understanding, leave the interface still.

Consider interaction frequency. Frequently used controls should respond immediately or with minimal motion. Reserve more elaborate choreography for infrequent, meaningful transitions. Users must not wait for decorative movement before continuing.

## Shape the movement

Choose the property, distance, origin, duration, and easing to fit the component, platform, and task. Prefer opacity and transform when they communicate the change without expensive layout work. Use springs when gesture momentum or interruption matters, not as a default flourish. Coordinate several elements only when their sequence communicates hierarchy or cause and effect; otherwise let related elements move together.

Motion must be interruptible when users can act again. Entry and exit should preserve spatial logic. Follow the project's existing motion tokens and animation library; avoid adding dependencies for small transitions.

## Accessibility and performance

Respect `prefers-reduced-motion`. Remove nonessential travel, parallax, looping, and stagger while preserving state information and control. Use a still or restrained fade where suitable. Never rely on animation alone to communicate an essential status. Check focus and pointer behavior while motion is active, and profile costly or repeated effects on representative devices.

## Review checklist

- Is the purpose apparent?
- Does motion start promptly and finish before it becomes an obstacle?
- Can the user interrupt or reverse it?
- Does the sequence remain clear when triggered rapidly?
- Does reduced-motion mode preserve meaning and control?
- Does the implementation fit existing tokens, tools, and performance constraints?

Avoid universal timing numbers. Start with the product's motion system and validate perceived speed in context.
