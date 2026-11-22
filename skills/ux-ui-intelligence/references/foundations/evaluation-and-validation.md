# Evaluation and validation

**Type:** foundation. **Owner:** `UXI-FND-EVALUATION`. **Applies:** expert inspection, product review, testing a proposal, assessing change. **Does not apply:** representing expert opinion or automated scans as user validation or full conformance.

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

## Accessibility check scope

For web interfaces, identify applicable WCAG 2.2 criteria and test the relevant states rather than claiming “WCAG compliant” from a visual scan. Include keyboard access and visible/not-obscured focus, names/roles/states, error identification and recovery, contrast, zoom/reflow, target size, text alternatives, and reduced motion as applicable. WCAG criteria are normative conformance requirements; WAI-ARIA APG patterns are implementation guidance for complex widgets and carry specific keyboard/focus behavior. A role assignment alone does not establish accessibility.

Use the [WCAG 2.2 standard](https://www.w3.org/TR/WCAG22/) and the [WAI-ARIA APG](https://www.w3.org/WAI/ARIA/apg/) for applicable requirements and widget behavior.

Combine automated checks with keyboard use, zoom/reflow, and assistive technology testing for the interaction under review. Record browser/AT combinations and known limitations when compatibility matters. Include people with disabilities in research when feasible and relevant; expert review is useful but not a substitute for their lived experience.

## Related

See [review interface](../workflows/review-interface.md), [validate and report](../workflows/validate-and-report.md), and [human behavior and cognition](human-behavior-and-cognition.md).
