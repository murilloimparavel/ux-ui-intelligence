# Review an interface

**Type:** workflow. **Owner:** `UXI-WF-REVIEW`. **Use when:** reviewing an existing screen, component, or journey and reporting prioritized issues. **Do not use for:** an implementation request that only needs a small scoped change.

1. Define user, task, surface, viewport, scope, and unknowns.
2. Walk the task before judging. Record what is observed, inferred, and proposed.
3. Inspect relevant states, keyboard/focus, responsive behavior, error and recovery paths.
4. Read only the relevant foundation, component family, and decision references from the index.
5. Write findings with location/state, evidence, user impact, confidence/unknowns, priority rationale, recommendation, and validation.
6. Prioritize by user cost and recovery. Do not invent frequency when exposure data is unavailable or split one root cause into many issues.
7. State limitations and the next test that could change the recommendation.

Separate the type of evidence for each finding. A design critique assesses whether hierarchy, language and flow support the stated task; label it expert judgment unless tested with users. A technical audit checks observable implementation contracts such as focus, accessible names, state, reflow or measured performance; cite the code or runtime observation and the environment. A visual review needs a rendered surface or current trusted captures; a static code review cannot verify visual balance, actual focus behavior, or user comprehension. Combine these views when useful, and report untested states rather than assigning an unsupported overall score.

When reviewing web code, trace the relevant controls and data states through their component and route: identify labels/names, semantics, focus behavior, errors, URL state, and content overflow where applicable. Locate each finding in a file or rendered state and reproduce it when possible. Use the project's own stack guidance for framework-specific performance decisions, and measure before proposing virtualization or new dependencies. Code evidence can identify risks; browser, keyboard and assistive-technology behavior require the corresponding runtime checks.

### Rendered verification when available

For a requested UI implementation or review, establish the task, revision, route, test data, supported viewports and permissions. Inspect relevant source and run the application only when authorized and practical; use existing browser tools and project dependencies. Do not install a browser or framework merely to satisfy a checklist. In the rendered surface, walk the task and its relevant initial, loading, populated, empty, error and recovery states. Exercise keyboard entry, focus visibility and return, pointer/touch alternatives, responsive layout, zoom/reflow and reduced motion where applicable; use schema-plausible stress data without exposing private data. Verify asynchronous and retry behavior when the environment permits.

For each defect capture severity rationale, location and state, reproduction, observed evidence, task impact, proposed or applied correction and regression check. If implementation changes are authorized, correct reproduced defects in scope and repeat the affected journey. Distinguish source review, automated checks, visual/browser inspection, assistive-technology checks and user studies in the result. An automated accessibility scan or screenshot cannot establish full WCAG conformance. If the app, a particular state, assistive technology or browser is unavailable, mark that check **NOT TESTED** with the reason; no browser is required for a documentation-only task.

**Output:** concise scope note, evidence-labeled findings, prioritized recommendations, unknowns, validation plan. Expert review is not user validation.
