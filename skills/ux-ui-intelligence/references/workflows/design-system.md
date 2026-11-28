# Create, document, and evolve a design system

**Type:** workflow. **Owner:** `UXI-WF-DESIGN-SYSTEM`. **Use when:** creating a reusable system for a new product or diagnosing, documenting, or evolving an existing one. **Do not use for:** a one-off screen refinement that can follow the established system, or a request to implement a single component without broader system decisions.

Use the smallest stage set that supports the decision. A design system is a product capability for making repeated interface decisions consistently; it is not a requirement to build a component library or catalogue every UI pattern. Keep observations, interpretations, proposals, implementation, and validation distinct. Do not invent existing tokens, conventions, screens, usage frequency, user research, adoption, or conformance.

## 1. Frame the work and diagnose the starting point

Record the purpose, user tasks and product surfaces in scope, supported platforms, constraints, decision owner, available evidence, and requested deliverable. Identify the highest-cost repeated decisions or known inconsistencies. Mark unknowns explicitly.

Choose the track from evidence:

- **Existing product:** inspect representative routes and states, source and rendered UI when available, current tokens/styles, shared components, dependencies, platform conventions, and existing documentation. Start with what is actually shipped. Record inconsistencies and local exceptions instead of silently recasting them as system rules.
- **New product or area:** there is no legacy system to audit. Derive a prospective inventory from evidenced user needs, workflows, content, platform, and constraints. Label choices as proposed or assumed; do not present them as established patterns or validated decisions.
- **Mixed or partial evidence:** use the existing-product track for what can be observed and the new-product track for gaps. Record access limits, route/state coverage, environment, and what could not be inspected.

Separate three questions: what repeats, what should be shared, and what should remain task- or platform-specific. Repetition alone does not prove a shared abstraction is useful.

## 2. Build a traceable inventory

Inventory only enough to decide what to retain, define, test, or defer. Link every entry to a route/screen, source location, screenshot or artifact, task, and evidence note where available. A spreadsheet, Markdown table, or existing repository format is sufficient; do not introduce a tool or dependency just for the inventory.

Use explicit lifecycle labels for every record:

- **Observed:** directly found in source, rendered product, or supplied artifact; include where and how it was observed.
- **Proposed:** a candidate inferred from a task, gap, constraint, or design decision; include assumptions and rationale.
- **Implemented:** present in the named code/design artifact and revision; implementation alone does not establish that it works.
- **Validated:** checked against stated criteria using a named method and environment; record result, date/revision, and limits. Validation is claim-specific, not a blanket quality stamp.
- **Deprecated:** still known to consumers but superseded or scheduled for removal; name the replacement, migration path, owner, and removal condition/date.

Do not collapse states into a single “done” flag. A component can be implemented but unvalidated; a proposed pattern can be evaluated without being implemented. Keep evidence links and confidence beside the status.

Suggested inventory fields:

| Field | Record |
| --- | --- |
| ID and item | Stable identifier and route, token, component, pattern, or guideline name |
| Scope and task | Product area, user task, platform, and relevant role/permission boundary |
| Evidence | Source/path/state, capture or observation method, revision/date |
| Status | One of the lifecycle labels above |
| Decision | Keep, consolidate, define, replace, defer, or remove, with rationale |
| Contract | Purpose, input/output, behavior, states, responsive and accessibility needs |
| Ownership | Responsible team/person, consumers, review trigger/date |
| Confidence and limits | What is known, what is inferred, and what remains unchecked |

When using searches or automated scans to find tokens, components or consumers, record paths, file types, languages and detection limits. Spot-check representative known cases against source or rendered usage. A zero-result scan does not establish absence if aliases, generated code, runtime values or unsupported syntax were not covered; treat counts as evidence for investigation, not automatic consolidation criteria.

Inventory representative **screens and flows** (entry points, task steps, interruptions, completion, recovery), **foundations/tokens** (color roles, type, spacing, sizing, borders, elevation, motion, breakpoints where relevant), and **components/patterns** (instances, variants, states, behavior, and consumers). Avoid exhaustive screenshot collection when a small sample can establish the decision.

## 3. Use a family checklist to find relevant gaps

Treat this list as a **relevance prompt**, not a build plan or completeness target. Select families only when tasks, product evidence, platform needs, risk, or repeated work justify them. A family may be supplied by native controls or composed from existing primitives.

- Foundations: color and semantic status, typography, spacing/layout, density, icons, elevation/borders, motion, responsive rules, localization and content conventions.
- Navigation and structure: global/section navigation, breadcrumbs or location cues, tabs, links, menus, command/search entry points, overlays, dialogs, drawers, tooltips.
- Inputs and decisions: text inputs, selection controls, date/time, uploads, editors, forms, validation/error summaries, settings, permissions, destructive or consequential actions.
- Search and collections: search, filters, sorting, pagination, saved views, lists, cards, tables, grids, bulk selection/actions, empty and large-data handling.
- Feedback and task status: inline and page messages, notifications, banners, progress, loading, success/failure, undo, onboarding/help, offline and retry states.
- Domain/specialized UI: charts, dashboards, maps, calendars, inboxes, messaging, collaboration, identity, financial or safety-critical workflows, commerce, marketplaces, and subscription services, only where relevant. For commerce, consider product discovery, variants, price and availability, cart, checkout, payment failure/retry, delivery or order status, and returns when product tasks include them. For marketplaces, consider buyer and seller tasks, listings, discovery, transactions, trust evidence, disputes, and recovery. For subscription services, consider setup, plan limits, billing, cancellation, and data portability; for plan comparisons, make billing cadence, total cost, conditional discounts, and downgrade/cancellation consequences understandable before commitment. Treat these as relevance prompts, not conversion goals or mandatory artifacts.
- Organization setup: admin and member tasks, identity/SSO, roles, imports/integrations, migration, readiness, audit, and export where supported by the product model.
- Mobile context: supported devices and input methods, constrained connectivity, interruptions and resume, offline/sync behavior, and recovery where they affect core tasks.
- Cross-cutting behavior: keyboard and focus, assistive technology semantics, touch/pointer, zoom/reflow, responsive layouts, reduced motion, RTL/locales, permissions, privacy, performance, resilience.

For each considered family mark **relevant**, **not relevant with reason**, or **unknown**. “Unknown” means investigate only if the decision depends on it. Do not create components to fill checklist rows.

## 4. Select work by user value, reuse, and risk

For each candidate token, component, or pattern, state the task it supports and compare:

1. User cost addressed: task frequency if evidenced, consequence of mistakes, effort, comprehension, confidence, and recovery. If frequency is unknown, say so.
2. Reuse and consistency: number and diversity of real consumers, whether the same contract recurs, and whether variation is intentional.
3. Risk and constraints: accessibility, permissions, data loss, privacy, security, regulatory or domain consequences, localization, and operational failure.
4. Alternatives and total cost: native/platform control, existing primitive, composition, custom abstraction, or leaving behavior local. Include maintenance, documentation, migration, performance, and dependency costs.
5. Evidence and reversibility: confidence in the need, cost of a wrong abstraction, ease of piloting or removing it, and the smallest useful validation.

Prefer native semantics and controls when they meet the task and platform requirements. Prefer composition when existing primitives can express a stable contract without obscuring ownership of keyboard behavior, validation, semantics, or responsive behavior. Create a shared abstraction when it removes recurring decisions and its contract remains understandable across consumers. Keep specialized behavior local when shared treatment would hide meaningful domain or task differences.

Prioritize a small coherent tranche. A simple ranking can use **impact, reuse, and risk** against **implementation, adoption, documentation, and migration cost**, but do not turn unsupported estimates into precise scores. Record the reason for inclusion, deferral, or rejection.

## 5. Define foundations and semantic tokens

Start from observed values and supported themes/platforms. Where a stable shared role is useful, distinguish raw/primitives from semantic roles and component-specific decisions. Example semantic roles include text, surface, border, focus indication, and status; these are examples, not a required token schema. Name tokens for their role rather than encoding one component's incidental appearance. Keep alias chains short and traceable.

For each token, document name, meaning, value/source, theme/platform scope, consumers, lifecycle status, contrast or other constraints, and migration notes. For multiple brands or themes, map shared semantic roles and intentional overrides, identify missing mappings, and validate representative consuming states in each supported combination; do not require a shared component or runtime theme switch without a product need. When the system supports multiple brands, themes or platforms, a small compatibility matrix can record which component, state and environment combinations are supported, verified, unknown or intentionally excluded. Choose representative combinations according to risk; do not imply that untested combinations passed. Treat missing mappings and circular aliases as unresolved design or data errors: trace affected consumers and resolve ownership and intended meaning before choosing a fallback. Do not silently copy values from another theme or break a cycle by substituting an arbitrary value. Avoid duplicating values under multiple names without a meaningful semantic distinction. Do not tokenize one-off values without a clear need. Verify colors in real states, including focus, disabled, error, and selected where applicable.

Use an exchange format only when interoperability or tooling requires it. The [W3C Design Tokens Community Group Format Module](https://www.w3.org/community/reports/design-tokens/CG-FINAL-format-20251028/) specifies a token exchange format; it is a Community Group report, not a W3C Recommendation and not a mandate to adopt tokens. Prefer current official documentation for implementation-specific syntax.

## 6. Specify component and pattern contracts

For each selected component or composed pattern, write a concise contract before treating styling as complete:

- Purpose, intended tasks, content/data shape, and contexts where it fits or does not fit.
- Semantic element/role and accessible name/description; keep native semantics where they fit.
- Inputs, outputs, events, state ownership, validation, persistence, and permission behavior.
- Variants and meaningful states: initial, populated, empty, loading, partial, error, success, disabled, read-only, selected, focus, permission-limited, and recovery as applicable.
- Keyboard interaction and focus entry, movement, return, and visibility; pointer/touch behavior where relevant.
- Responsive/reflow, zoom, localization/long content, reduced motion, and large-data/performance constraints.
- Do/avoid guidance, examples, known exceptions, and composing primitives without losing responsibility boundaries.

Do not include every theoretical state. Include states that are reachable or materially affect task completion, comprehension, access, or recovery. Use [W3C ARIA Authoring Practices Guide](https://www.w3.org/WAI/ARIA/apg/) for relevant widget interaction examples, while recognizing that APG patterns are practice guidance, not a requirement to use ARIA widgets when native HTML works. Check applicable [WCAG 2.2](https://www.w3.org/TR/WCAG22/) criteria separately for conformance claims.

Use [GOV.UK Design System components](https://design-system.service.gov.uk/components/) as a public-service example catalogue and source of decision prompts. Its patterns are context-specific examples, not defaults for every product. Read the full source guidance and adapt only after comparing tasks, language, policy, platform, accessibility, and evidence.

### Align design and implementation when both exist

Map the design component and its variants to the actual implementation, props, slots, token roles, states, and supported responsive behavior. Identify the source of each decision and its version, owner, and consumers; record missing mappings and intentional differences separately from defects. Where token synchronization exists, define its direction and how conflicts are resolved before applying updates. Compare representative rendered states rather than assuming that matching names or static values prove fidelity. Do not introduce a design tool, server, automatic synchronization, or exact parity target solely to satisfy this check.

When structured component metadata helps a real consumer, include the canonical export or artifact, purpose, contract, states, dependencies, and evidence/version; validate it against the implementation and distinguish planned from shipped. For agent or machine consumers, record the intended use, provenance, version and how stale or unavailable metadata is detected and handled; prefer consulting the implementation when metadata cannot be trusted. A generated registry does not prove accessibility or behavior.

## 7. Document for discovery and use

Create only the documentation needed for the selected tranche. A component page should let a designer or engineer answer: what is it for, when should I use or avoid it, how does it behave, what states and accessibility obligations apply, how do I compose it, and what is implemented versus only proposed? When translating audit findings into a change handoff, link each relevant finding to the affected component or contract, proposed change, observable acceptance criteria, and verification method. Identify dependencies and unknowns; verify affected files and consumers instead of assuming them from a registry. Keep effort and impact estimates labeled as estimates, and do not skip checks solely because a change is considered quick.

Possible artifacts include:

- System overview: purpose, scope, supported platforms, owners, principles/constraints, contribution route, and links to canonical sources. When documenting a principle, connect it to a real recurring decision and state where another constraint or stronger evidence takes precedence; do not turn principles into slogans or automatic rules.
- Token reference: semantic map, themes, values, constraints, lifecycle, and code/design mapping.
- Component/pattern pages: contract, examples, states, responsive/accessibility guidance, known limitations, implementation links, and migration guidance. Where a component renders dynamic strings, document and test representative variable substitutions, plural forms, and fallback behavior with realistic data.
- Decision log and changelog: date/revision, decision, evidence, trade-offs, owner, status, and review trigger. For consumer-facing changes, identify impact, replacement and practical migration steps or before/after examples when needed.
- Adoption/migration notes: consumers, compatibility, rollout, exceptions, deprecation and removal conditions.

A rendered or interactive documentation page may help when users need to inspect live variants, states, or code examples, **if requested or justified by the working environment**. First check existing documentation infrastructure and maintainers. Do not create a product-facing page, add a dependency, or build a new docs application merely because a system exists. If no documentation site is available, a concise Markdown reference or existing design-file artifact is adequate.

## 8. Govern change, adoption, and migration

Name system ownership, decision authority, contribution/review path, supported consumers/platforms, versioning or release policy, and review cadence or change triggers. For a consequential shared change, a short decision proposal can capture the problem, alternatives, affected consumers, contract implications, accessibility, migration and open questions before implementation; scale review and approval to the actual team and risk. Define how local exceptions are recorded and when they should be revisited. Governance should match team size and release model; avoid process that costs more than the change it controls.

Classify changes by actual consumer compatibility, not by visual size alone. For a breaking contract or token change, identify consumers, replacement, migration steps, rollout order, compatibility window where feasible, removal condition, and rollback path. Before deprecating, find usage where tooling permits; do not claim a migration is complete without checking consumers. A system-specific guide such as [Carbon's versioning approach](https://github.com/carbon-design-system/carbon/blob/021b5384a4ac7a77258b158228f547be8fb0a06e/docs/guides/versioning.md) is an example, not a universal release rule.

For a scoped release, record the artifact and version, environment or channel, affected consumers, compatibility, release owner and required approvals. Where rollout risk warrants it, use a staged release, define observable stop and rollback criteria before publishing, and verify representative consumers after release; distinguish a rollback plan from an executed rollback. Follow the user's authorization and project release process.

When using adoption or health metrics to make a decision, define the question, baseline, population and denominator, time window, source and limitations. Track friction or defects alongside usage; a percentage or target alone does not establish quality. Avoid collecting personal tracking data unless necessary and authorized.

Plan adoption around an actual consuming task: choose representative consumers, identify their specific barriers and support needs, provide examples and a contact path, gather friction and exceptions, and check whether teams can discover, understand, and correctly use the system. Adoption or component counts alone do not establish usability or quality. Do not force a migration where an exception better serves the task or platform.

## 9. Validate claims proportionately

Write criteria before checking. Select checks based on the contract and risk:

- Static/design review: token mapping, naming, hierarchy, component consistency, content and documented exceptions.
- Implementation checks: rendering, type/API, state behavior, responsive behavior, focus and keyboard, localization, supported browsers/platforms, performance at representative scale.
- Accessibility checks: automated checks plus manual keyboard/focus and relevant assistive technology; verify applicable WCAG criteria and APG interaction expectations. An automated scan or an APG example does not establish full conformance.
- Task evaluation: realistic task, plausible errors, interruption, delayed/unavailable response, correction and recovery; observe the criteria that drove the design. Do not call expert inspection user validation.
- Consumer regression: check actual consuming screens and states after shared changes, not only the isolated library story.

For visual regression, select representative high-risk variants and consumers, stabilize test data and rendering environment, review diffs against intentional changes, and document when baselines were approved. Pixel differences are prompts for investigation, not evidence of functional or accessibility correctness. Choose tooling and tolerances for the product; avoid universal thresholds or exhaustive screenshots.

Record method, build/revision, environment, cases/states, results, failures, unavailable checks, and limitations. Label claims narrowly: implemented, visually inspected, keyboard checked, automated check passed, evaluated with participants, or validated against a stated criterion. Never infer broader success from one check.

## 10. Orchestrate work and apply governance

When a request uses the vendored [Design Markman squad](../design-markman/README.md), treat its manifest as a directory of optional references, not an executable agent runtime. Start with `squad.yaml` and `config.yaml`, then read only the matching task, workflow, checklist, protocol, or template from `../design-markman/source.zip`. From the skill bundle root, read one file with `unzip -p references/design-markman/source.zip squads-filtered/design-markman/tasks/ds-audit-codebase.md`; follow relevant sibling references from the same archive. Common routes:

| Need | Start with |
| --- | --- |
| New system or new area | `workflows/greenfield-new.yaml`, `tasks/ds-setup-design-system.md`: use as examples, label prospective decisions as proposed, and select only needed stages |
| Existing-system inventory or diagnosis | `workflows/audit-only.yaml`, `tasks/ds-audit-codebase.md`, `checklists/ds-pattern-audit-checklist.md` |
| End-to-end brownfield evolution | `workflows/brownfield-complete.yaml`, then inspect its named dependencies |
| Token mapping or exchange | `tasks/ds-extract-tokens.md`, `tasks/ds-token-w3c-extract.md`, `checklists/token-mapping-checklist.md`, `data/design-token-best-practices.md` |
| Component contract and composition | `tasks/ds-build-component.md`, `tasks/ds-compose-molecule.md`, `checklists/ds-component-quality-checklist.md`, `checklists/component-adaptation-checklist.md` |
| Accessibility review | `tasks/a11y-audit.md`, `tasks/aria-audit.md`, `checklists/ds-accessibility-wcag-checklist.md`, `checklists/ds-a11y-release-gate-checklist.md` |
| Refactor or migration | `tasks/atomic-refactor-plan.md`, `tasks/atomic-refactor-execute.md`, `checklists/atomic-refactor-checklist.md`, `checklists/ds-migration-readiness-checklist.md` |
| Orchestration or handoff | `tasks/ds-context-contract.md`, `tasks/ds-parallelization-gate.md`, `protocols/handoff.md`, `protocols/governance-execution-boundary.md` |
| Adoption and operations | `tasks/ds-designops.md`, `tasks/designops-maturity-assessment.md`, `checklists/designops-maturity-checklist.md`, `checklists/design-team-health-checklist.md` |

Before a substantial task or handoff, define its goal and scope, evidence, inputs and outputs, prerequisites, ownership, validation criteria, unresolved decisions, and follow-up. Keep prerequisite work sequential. Parallelize only independent reviews when delegation is authorized, give reviewers identical scope and evidence, and reconcile located findings with impact and confidence. Do not claim that an upstream agent ran when only its role metadata is available.

Keep governance decisions distinct from implementation. Governance establishes shared tokens, component contracts, checklists, deprecation rules, and release gates. Execution applies current decisions and reports conflicts or gaps instead of silently making a local implementation canonical. This separation concerns work and decision rights; it does not require separate people or agents. Missing rules remain open decisions, while task-specific exceptions stay visible when they preserve real user or platform needs.

Treat upstream checklists as prompts, not automatic pass/fail scores. In particular, upstream accessibility checklists can conflate WCAG versions and target-size criteria; check the actual applicable criterion and exceptions against the authoritative standard before making a conformance claim. Do not average compliance across criteria or infer conformance from a score. Treat pre-checked boxes and historical QA reports as source examples until their scope, revision, environment, method, and results are independently verified for the current work. Avoid fixed token-coverage, reduction, component-count, or test-coverage targets as proof of system quality. Similar values can serve different semantic roles; review each proposed consolidation in context and check affected consumers. Do not apply upstream auto-fixes, promote generated artifacts as canonical, or install tooling unless the task authorizes that work and the project supports it.

Follow relevant linked checklists and supporting references, but apply only criteria appropriate to the component, journey, stack, and risk. For changed shared UI, set blocking criteria before implementation. When applicable, check the component contract and evidence, accessibility and interaction, reachable resilience states, representative consumers, and the host project's lint/type/build/test commands. Block completion for unresolved critical functional or accessibility failures. Record lower-severity follow-up, unavailable checks, and limits. A catalog does not make listed components canonical or validated.

The selected upstream subtree and unresolved external paths are recorded in [`design-markman/IMPORT.md`](../design-markman/IMPORT.md) and its [dependency audit](../design-markman/dependencies/README.md). Verify upstream paths before use. Do not substitute similarly named files from sibling squads without a separate scope decision, run vendored scripts, or assume AIOS, shadcn/ui, Storybook, Figma/MCP, or generated registry tooling is installed. For Hospeda Reservas, follow its `AGENTS.md` and frontend quality plan; the Astro blog remains a separate scope unless explicitly included.

## 11. Deliver in reviewable phases

A practical sequence is:

1. **Scope and diagnosis:** task/surface boundary, existing/new track, evidence map, unknowns, representative inventory.
2. **Prioritized foundation:** smallest useful shared vocabulary, token roles or constraints, and decisions retained locally.
3. **Pilot contracts:** a few high-value components/patterns with complete relevant states and ownership boundaries.
4. **Implementation and consumer check:** use existing stack and docs environment; record changed artifacts and affected consumers.
5. **Validation and adoption:** checks tied to risk, findings, migration/support needs, and follow-up owner.
6. **Governance and evolution:** decision/change record, deprecations, review triggers, and next tranche based on evidence.

At each handoff provide: scope, inventory and status, selected/deferred items with rationale, contracts or artifacts, evidence links, validation performed and not performed, open risks/assumptions, owners, and next decision. State whether the deliverable is a diagnosis, proposal, implemented change, or validated outcome. Keep the report proportional; a small system decision does not require a comprehensive catalog.

**Output:** a scoped, evidence-linked plan or change containing only the artifacts needed for the decision. Include a lifecycle-labelled inventory, family priorities, token/component contracts, governance or adoption/migration guidance, and validation results only when the scope or affected decisions require them. For a narrow change, report its relevant contract, evidence, checks, limits, and next step without demanding a system-wide inventory or governance plan. Do not imply completeness, implementation, user validation, or conformance unless the corresponding evidence exists.

**Related canonical references:** [Visual systems and engineering](../foundations/visual-systems-and-engineering.md), [Human behavior and cognition](../foundations/human-behavior-and-cognition.md), [Interaction and states](../foundations/interaction-and-states.md), [Evaluation and validation](../foundations/evaluation-and-validation.md), [Audit a component](audit-component.md), [Review an interface](review-interface.md), [Validate and report](validate-and-report.md), [Design Markman import provenance](../design-markman/IMPORT.md).
