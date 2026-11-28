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

For web interfaces, select the WCAG 2.2 success criteria that apply to the content, task, and conformance target. Test relevant states and exceptions. Do not present a selection of criteria as a complete audit or call a product “WCAG compliant” based on a visual scan. WCAG success criteria are normative conformance requirements; WAI-ARIA Authoring Practices Guide (APG) patterns are informative implementation guidance for composite widgets, not a separate conformance standard.

Use the [WCAG 2.2 Recommendation](https://www.w3.org/TR/WCAG22/), its [Understanding documents](https://www.w3.org/WAI/WCAG22/Understanding/) for explanatory intent, and the [WAI-ARIA APG](https://www.w3.org/WAI/ARIA/apg/) where a custom widget needs interaction guidance. Confirm exact criterion wording, level, applicability, and exceptions in the Recommendation. A role assignment or a matching APG example alone does not establish accessibility.

### Choose criteria from the actual interface

Use these as common starting points, not a complete or mandatory checklist. Follow the relevant criterion link to confirm its text, level, and exceptions. Record only criteria that bear on the reviewed content and task; explain exclusions where they could otherwise be misunderstood.

| Concern | WCAG 2.2 criteria to consider | Contextual evidence to collect |
| --- | --- | --- |
| Text and component contrast | [1.4.3 Contrast (Minimum), AA](https://www.w3.org/TR/WCAG22/#contrast-minimum); [1.4.11 Non-text Contrast, AA](https://www.w3.org/TR/WCAG22/#non-text-contrast) | Measure the foreground/background pair in the actual state, including hover, focus, disabled or selected states where relevant. Where transparency, gradients or imagery affect the rendered result, inspect the actual composited foreground and background across relevant content and states; a token value alone may not represent the visible pair. Check meaningful icons, boundaries, and indicators under 1.4.11. Account for the criteria's exceptions rather than applying a ratio mechanically to every pixel. |
| Reflow and magnification | [1.4.10 Reflow, AA](https://www.w3.org/TR/WCAG22/#reflow); [1.4.4 Resize Text, AA](https://www.w3.org/TR/WCAG22/#resize-text) | At the criterion's specified viewport equivalent and text magnification, inspect the real task for loss of content/function, two-dimensional scrolling where it should not be needed, clipping, and overlap. Reflow and text resizing are related but distinct checks. |
| User text-spacing overrides | [1.4.12 Text Spacing, AA](https://www.w3.org/TR/WCAG22/#text-spacing) | Apply the criterion's stated line, paragraph, letter, and word spacing values. Check that content and controls remain available; do not mistake this test for a preferred typography preset. |
| Status changes | [4.1.3 Status Messages, AA](https://www.w3.org/TR/WCAG22/#status-messages) | Trigger a real save, validation, result-count, or loading update. Check whether the message is programmatically determinable and available to assistive technology without moving focus when the criterion applies. |
| Accessible names, roles, and values | [4.1.2 Name, Role, Value, A](https://www.w3.org/TR/WCAG22/#name-role-value); for images, consider [1.1.1 Non-text Content, A](https://www.w3.org/TR/WCAG22/#non-text-content) | Inspect the control's computed name, role, and state/value while operating it. Check whether an image alternative communicates its purpose in context, including when a null alternative is appropriate. Avoid assuming that a visible label or ARIA attribute is exposed correctly. |
| Link purpose | [2.4.4 Link Purpose (In Context), A](https://www.w3.org/TR/WCAG22/#link-purpose-in-context); where applicable, [2.4.9 Link Purpose (Link Only), AAA](https://www.w3.org/TR/WCAG22/#link-purpose-link-only) | Review the link text with its programmatically determined context and in lists of links. Ask whether a person can distinguish destination or action in the real task; do not silently substitute the stricter AAA criterion for the applicable target. |

Other concerns, including keyboard operation, focus visibility, error identification, target size, dragging alternatives, authentication, and motion, may matter for the same flow. Select those from observed interaction and user needs, then check their exact WCAG text. A table of examples cannot establish full conformance.

### Make browser and assistive-technology tests representative

Choose the browser, operating system, input method, and assistive technology from the product's supported platforms, intended audience, and task risk. Prefer combinations participants actually use or that the product promises to support. Examples such as NVDA with Firefox or Chrome on Windows, VoiceOver with Safari on macOS or iOS, and TalkBack with Chrome on Android are options to consider, not universal defaults. A native mobile app should be tested with its platform's accessibility services and controls; a web-only browser setup does not represent native behavior.

For each finding, record the exact combination and version where known, viewport/device, input mode, relevant settings, task and state, observed result, and any limits of the test. Mark combinations that were not tested. A result from one browser/AT pairing does not establish support for all pairings. Emulators, automation, and short expert checks can expose some issues but do not reproduce every user's configuration, expertise, or lived experience.

Test a realistic journey, not a sequence of isolated widgets: locate an item, operate the control, understand confirmation or error feedback, recover if needed, and continue or leave. Use keyboard-only operation where applicable; inspect focus entry, movement, exit, visibility, and return. With screen readers, verify the information announced at the point it matters, including names, roles, values, grouping, and status updates. Include people with disabilities in research when feasible and relevant. Expert review and automated tools are useful evidence, not substitutes for participant experience or a complete conformance evaluation.

### Prefer native controls; consult APG for custom composites

Start with native HTML elements and platform controls when they provide the needed behavior. Native controls generally bring established semantics and browser or operating-system interaction behavior, while custom controls require authors to recreate and maintain those details. Verify the rendered name, state, keyboard behavior, and platform exposure rather than assuming native markup is sufficient.

When a custom composite widget is necessary, consult the relevant APG pattern and its keyboard-interface guidance for expected focus and key behavior, then test the implemented widget in its real task and target combinations. APG is practical design guidance, not a normative WCAG criterion, a certification, or proof that a pattern fits every product context. Prefer a simpler native interaction where that better serves the task.

The scoping review [“Web accessibility barriers and their cross-disability impact in eSystems”](https://bura.brunel.ac.uk/handle/2438/29649) synthesized 112 studies and highlights that barrier impact can differ across disability groups and that compliance-oriented measures do not capture every dimension of impact. Use it to motivate context-sensitive research and reporting, not to claim that a particular design choice causes a particular outcome: a scoping review maps and summarizes a research landscape, and the authors identify further qualitative and multinational research needs. Its findings do not replace testing with the people, tasks, languages, and platforms relevant to the product.

### Route high-impact interaction decisions to exact criteria

Check the normative WCAG text for the applicable conformance target and exceptions. The following examples often change a component decision; they are not a complete WCAG audit:

| Design question | WCAG 2.2 criterion | Decision implication |
| --- | --- | --- |
| Can a drag action be completed another way? | 2.5.7 Dragging Movements, AA | Provide a single-pointer alternative that does not require dragging unless dragging is essential. Keyboard access alone does not satisfy this criterion for pointer users. |
| Are small targets acceptable? | 2.5.8 Target Size (Minimum), AA | Check the 24-by-24 CSS pixel minimum or an explicitly listed spacing, equivalent-control, inline, user-agent, or essential exception. This minimum is not an ergonomic optimum. |
| Can a sticky header obscure focused content? | 2.4.11 Focus Not Obscured (Minimum), AA; 2.4.12 (Enhanced), AAA | Verify that keyboard focus is not entirely hidden for AA. Full non-obscuration is the enhanced AAA criterion; do not conflate the levels. |
| Does an interaction trigger motion beyond a simple fade/color change? | 2.3.3 Animation from Interactions, AAA | Provide a way to disable nonessential interaction-triggered animation at this level. This is AAA, not a WCAG 2.2 AA requirement. Separately check 2.2.2 for qualifying automatically moving/blinking content. |
| Does authentication require cognitive function tests? | 3.3.8 Accessible Authentication (Minimum), AA | Check the criterion's alternatives and exceptions; do not add memory/puzzle barriers without an allowed alternative. |

Use W3C's [Understanding WCAG 2.2](https://www.w3.org/WAI/WCAG22/Understanding/) for explanatory intent and examples. It is informative guidance; the WCAG Recommendation is normative. Record the criterion, level, state, exception relied upon, and test evidence. Checking these examples, automated scans, or a widget recipe does not establish overall conformance. The [ARIA APG keyboard-interface guidance](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/) informs widget implementation and remains distinct from WCAG success criteria.

Combine automated checks with manual task-based testing appropriate to the interface. Record the tested browser/AT combinations and known limitations when compatibility matters.

## Related

For accessibility findings, identify the exact component, state, browser/assistive-technology combination, applicable criterion and observed effect. Test the full keyboard path including entry, operation, exit and focus return; inspect accessible names and state changes, then test relevant screen readers when available. Explicitly mark untested combinations and never infer whole-site conformance from a component or automation result.

See [review interface](../workflows/review-interface.md), [validate and report](../workflows/validate-and-report.md), and [human behavior and cognition](human-behavior-and-cognition.md).
