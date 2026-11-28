# Wave 28 design review

Scope: eight specified design-squad-sav documents, read in full. Compared against the current UX/UI Intelligence skill (`skills/ux-ui-intelligence/SKILL.md`), its reference index, and relevant component/foundation references: Search and filtering, Collections and data grids, Interaction design and states, Evaluation and validation, Visual systems and engineering, and Human behavior and cognition. This is a document-only review. No snippets were executed and no rendered interface or accessibility conformance was validated.

## Summary

The squad documents are useful as compact pattern inventories, taxonomies, and visual examples. UXI is clearer where it ties choices to user task, data/query constraints, permissions, states, reversibility, and exact accessibility guidance. Retain the examples and hierarchy, while upgrading prescriptive rules that are not universal, semantics that are incomplete, and classifications that mix unlike concepts. No wholesale rewrite is recommended.

## Per-file review

### `lib/patterns/progressive-disclosure-patterns.md`

**Disposition: Keep, with focused wording and accessibility upgrades.** The examples (accordion, read-more, staged form, KPI drill-down, teaser, contextual controls) communicate several disclosure mechanisms quickly. The UXI interaction reference is clearer on the decision rule: defer optional complexity only when it helps, keep essential settings and consequences discoverable, and preserve forms after recoverable errors. The source's “prioriza o que 80% ... 80%” and required user testing/NASA-TLX/SUS framing imply universal thresholds and routine measurement without evidence; UXI instead treats cognitive load as a hypothesis and chooses validation proportionate to risk.

**Useful upgrades:** Remove the 80/80 and “reduz cognitive load mensurável” claims or mark them as non-general heuristics. Add when-not-to-use guidance (frequent switching, hidden critical information, or extra steps that impede task completion). For accordions, state heading/button semantics, expanded state synchronization, keyboard operation, and focus behavior. For staged forms, specify step count/progress, back navigation, preserved values, validation/recovery, and when review/confirmation is justified. Hover-only disclosure must have a keyboard/touch route; swipe actions need a visible alternative. Feature teaser should not imply hidden/locked content is available unless plan/access facts support it.

### `lib/patterns/responsive-adaptation-patterns.md`

**Disposition: Keep the pattern examples, revise the universal constraints.** The layout sketches make reflow, priority navigation, off-canvas, table adaptation, and adaptive content concrete. UXI Visual systems and engineering is more precise in asking for component purpose, states, content rules, responsive behavior, and platform needs. The source's fixed breakpoints, “always avoid horizontal scroll,” 44x44 mobile target, and truncating mobile title are too categorical. Content-driven breakpoints and real content checks are useful, but a responsive decision depends on task and data; tables may retain two-dimensional presentation where necessary and must preserve information/function.

**Useful upgrades:** Mark breakpoint values as illustrative starting points, not device standards. Replace title truncation and arbitrary content hiding with explicit prioritization that preserves essential content, labels, and actions. Say to reflow where the content and applicable WCAG criterion require it, while documenting justified exceptions. Distinguish WCAG 2.2 AA 24-by-24 CSS px target-size minimum and exceptions from a larger ergonomic target recommendation; do not conflate them. Add keyboard/focus order, zoom/reflow, text spacing, touch alternatives, and reduced-motion considerations to off-canvas and adaptation examples. Container queries are an implementation option, not an availability guarantee.

### `lib/patterns/search-patterns.md`

**Disposition: Keep, but align behavior rules with the search contract.** The examples cover a broad useful range. UXI Search and filtering is substantially clearer and more precise about scope, searchable fields, access boundaries, matching, query retention, loading/stale results, server versus local filtering, permission limits, privacy, and truthful latency measurement. The source's fixed “2+ characters,” 300 ms debounce, 7–10 suggestions, <500 ms result target, and fuzzy matching as a default are unsupported universal prescriptions. It also conflates global command/navigation search with entity search in places.

**Useful upgrades:** Label counts and debounce as product-specific values calibrated to latency, typing, task urgency, and measured query behavior. State whether suggestions are accepted values or free text, and use combobox guidance only when users navigate/select suggestions. Separate command/destination search from record/content search and clarify each scope. Specify loading, no-data versus no-match, partial/error/permission states; prevent stale responses replacing newer results. Promise fuzzy matching, URL persistence, or full-collection coverage only when implemented. Include query privacy/retention and authorization-aware indexing; avoid fabricated example counts/timings in reusable copy or label them illustrative.

### `lib/patterns/table-filter-patterns.md`

**Disposition: Keep, revise widget semantics and add data-scope caveats.** Search/filter bar, active chips, advanced panel, and sort cycle are useful concepts. UXI Search and filtering gives the clearest rules: live filtering for small bounded fast collections; explicit apply for costly/advanced queries; visible, removable criteria; AND/OR semantics; reset pagination; server-side filtering for large/paginated/access-scoped data. Collections and data grids further clarifies semantic table versus interactive grid and accessible sort state. The source `role="listbox"` containing checkbox labels/buttons is an underspecified and likely conflicting composite pattern; native controls are safer absent a complete custom-widget contract. Its “5+ dimensions,” real-time count, and URL persistence are not universal.

**Useful upgrades:** Prefer native fieldset/legend, checkboxes, and buttons for multi-select filters unless a custom listbox is deliberately implemented to APG interaction behavior. Define draft/applied state, count reliability, result update timing, AND/OR rules, empty/no-match/error, clear-one/reset-all, and focus return on panel close. Preserve URL state only when refresh/back/share is a product goal. Clarify whether filtering/sorting applies across all authorized records or only the visible page. Keep sort direction programmatically exposed and ensure the third-click reset is communicated and useful.

### `lib/taxonomies/a11y-issue-taxonomy.md`

**Disposition: Keep as a starter index; correct criterion names/threshold framing and severity process.** Organizing issue labels under the four WCAG principles is useful for triage, and the taxonomy rightly includes keyboard, alternative text, errors, names/roles/states, and dynamic status. UXI Evaluation and validation is more precise: choose applicable WCAG 2.2 criteria, verify normative text and exceptions, record exact evidence and test limits, and do not treat a taxonomy or scan as conformance. The contrast numbers omit criterion level/conditions, “>3 per second” is incomplete as a flash rule, and “target size <24x24” ignores exceptions and context. Severity/SLA values and impact-group mapping are presented as fixed facts without local policy or evidence.

**Useful upgrades:** Attach WCAG success criterion IDs/levels and link to normative criteria; label thresholds with applicability and exceptions. For flashing, reference the exact applicable criterion rather than a shorthand threshold. Describe target-size issue as a candidate finding under WCAG 2.2 SC 2.5.8 with exceptions, not a blanket failure. Replace fixed SLA table with locally agreed triage policy based on impact, exposure, blockers, and recovery; label proposed defaults if retained. Record location, state, evidence, method, affected task, confidence, tested browser/AT/input, criterion, exception, and verification limits. Treat impact groups as prompts, not deterministic mappings, and avoid implying a given issue affects everyone in a group equally. Keep registry/retest instructions conditional on those artifacts and process existing.

### `lib/taxonomies/component-taxonomy.md`

**Disposition: Keep as vocabulary draft, not a required product catalog.** The functional grouping helps teams find common control families, and the single-place rule can make a basic index navigable. UXI's reference index and Visual systems and engineering are more precise about scope: its taxonomy indexes UX knowledge rather than the product's design-system catalog; actual components, shipped behavior, and legitimate platform/task variation take precedence. The source mixes component, variant, pattern, layout primitive, and container; “exactly one place” conflicts with valid composition and cross-cutting concerns. Atomic Design complexity categories are named but not defined in the tree.

**Useful upgrades:** Mark this explicitly as a non-exhaustive shared vocabulary, not a mandatory inventory or naming authority. Separate reusable components from patterns and layout primitives, or add cross-links/aliases for concepts with multiple roles. Define taxonomy inclusion and ownership, and replace “one place” with one canonical entry plus references. Add component purpose, applicability, states, responsive behavior, semantic/keyboard ownership, and known exclusions to any actual component spec. Avoid implying all projects need Figma/code parity or quarterly review absent ownership and need.

### `lib/taxonomies/interaction-taxonomy.md`

**Disposition: Keep categories, revise modality equivalence and completeness.** The click/pointer/keyboard/touch outline plus states and feedback is a handy checklist. UXI Interaction and states is clearer that interactions need trigger, preconditions, immediate feedback, outcome, and next action, with testing of focus entry/movement/exit/return, cancellation, repetition, errors, and recovery. “Keyboard deve poder replicar todas as acoes do mouse” is too narrow because pointer/touch actions may need an equivalent non-drag single-pointer path, and not every touch gesture maps directly to keyboard. The 44x44 plus 8px rule is a design target stated as if universal; WCAG 2.2 AA has a 24x24 minimum with exceptions. Feedback timing (<100ms) and haptic/audio examples are not universal requirements.

**Useful upgrades:** Treat modality equivalence as equivalent task completion, including a non-drag pointer alternative where needed, rather than literal action replication. Distinguish WCAG minimum from ergonomic target guidance and document exceptions. Add focus-visible/obscured, pressed/expanded/checked/invalid/current states as relevant; disabled behavior and explanation; async queued/processing/succeeded/failed/unknown where applicable; status announcements and reduced-motion. Label timing as product-specific and avoid required haptics/audio; provide perceivable alternatives and user control for nonessential sound. Note that ARIA APG patterns apply to custom composite widgets and are informative, not a substitute for native controls or WCAG conformance.

### `lib/taxonomies/pattern-taxonomy.md`

**Disposition: Keep as navigation aid; clarify overlapping ownership and boundaries.** The distinction between a component and a recurring UX solution is directionally useful, and the categories span common work. UXI's reference index separates component families, decision references, workflows, and internal taxonomy; it cautions that a taxonomy is not the product component/pattern catalog. The source includes component behaviors and UI states (search, pagination, empty/loading/error) alongside flows, data operations, and layouts, with duplicates such as multi-step form/wizard/stepper and master-detail/list-detail. “Document when to use” and periodic usability-data review are aspirations without a defined owner or evidence standard.

**Useful upgrades:** State taxonomy is a discovery index, not an exhaustive canonical library. Give each pattern one canonical name and link aliases/overlapping categories rather than treating synonyms as distinct entries. Distinguish state patterns, interaction patterns, task flows, and layout arrangements, or define why they coexist. For each pattern, add problem/task, applicability, contraindications, component dependencies, key states/accessibility concerns, and evidence/provenance. Review cadence should follow a named owner and actual changes; do not imply usability data validates a pattern without relevant method and context.

## Upgrade priority

1. Correct or qualify universal numeric rules and normative accessibility claims in responsive adaptation, search, filters, accessibility taxonomy, and interaction taxonomy.
2. Fix multi-select filter semantics and specify applied/draft state and scope.
3. Add state, recovery, permission, and stale-result guidance to search/filter patterns; add keyboard/touch equivalents to disclosure and responsive examples.
4. Clarify taxonomy boundaries and the distinction between an internal index and a product design-system catalog.
5. Retain concise sketches and examples, labeling invented data and thresholds as illustrative.

## Evidence limits

This review compares written guidance only. It does not execute the HTML/CSS examples, inspect actual product screens, test assistive technology, confirm external sources, or establish WCAG conformance or user outcomes. Recommendations above are editorial and design-system guidance derived from the current skill/reference text.

## Reconciliation with the current skill

No additional skill edits were warranted from this batch. The proposed safeguards for responsive behavior, query/filter states, stale results, permissions, native filter controls, taxonomy boundaries, criterion-specific accessibility reporting, and disclosure/recovery are already present in UXI's current component and foundation references with more explicit applicability and evidence limits. The full-text comparisons and decisions are recorded above; code snippets were not executed.
