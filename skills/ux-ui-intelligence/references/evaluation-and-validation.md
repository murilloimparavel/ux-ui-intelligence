# Evaluation and validation

Use this module when inspecting an existing product, testing a proposal, or deciding whether a change improved the experience.

## Review protocol

1. Define the user, task, surface, viewport, and scope. Record what is unknown.
2. Walk the task before judging. Note what the interface communicates, what action is available, and how the system responds.
3. Inspect relevant states and recovery paths. Use browser or assistive-technology tools only when available and authorized.
4. Compare observed behavior with user expectations, product constraints, and relevant accessibility or platform guidance.
5. Separate findings from proposed fixes. Prioritize by user impact, likelihood or exposure when known, and recovery cost. If frequency is unknown, say so and avoid false precision.

## Finding format

- **Location/state:** where it occurs.
- **Evidence:** observed behavior, source, test, or explicitly labeled expert judgment.
- **User impact:** what is delayed, blocked, misunderstood, or made error-prone.
- **Confidence and unknowns:** what is not established.
- **Priority:** critical, high, medium, or low, with a short rationale. Do not imply statistical measurement without data.
- **Recommendation:** the smallest coherent change that addresses the impact.
- **Validation:** the observation or test that would show whether it helped.

Do not inflate issue counts by splitting one root cause into several findings. A heuristic violation is a candidate issue, not proof of harm. Explain the user task and cost it creates. Combine expert review with user research when risk and decision value warrant it.

## Validation options

- **Usability test:** observe representative participants attempting realistic tasks.
- **Accessibility review:** combine automation with keyboard, zoom/reflow, and assistive technology checks appropriate to the surface.
- **Prototype comparison:** test competing concepts against the same task and success criteria.
- **Telemetry:** inspect task completion and error patterns when instrumentation is reliable and privacy-respecting.
- **Regression review:** repeat important journeys and states after implementation.

Specify success criteria before testing. Do not report an expert walkthrough as user validation, or an automated accessibility scan as full conformance.
