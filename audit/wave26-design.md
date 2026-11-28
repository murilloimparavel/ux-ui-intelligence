# Wave 26 review: design tokens, workflow, and component snippets

**Scope:** exactly the eight assigned files, in inventory order, read in full from the pinned snapshot at `work/aiox-source/squads-filtered/design-squad-sav/`. Comparison target: current `skills/ux-ui-intelligence/SKILL.md`, especially `references/workflows/design-system.md`, `references/components/inputs-and-forms.md`, `references/components/feedback-notifications-onboarding.md`, `references/components/collections-and-data-grids.md`, and `references/foundations/evaluation-and-validation.md` / `interaction-and-states.md`.

**Recommendation:** no wholesale incorporation. The current UXI workflow is more precise about evidence, lifecycle, choosing scope, validating claims, and not treating examples as mandatory outputs. Several component snippets offer useful topic coverage but are too generic or technically oversimplified to import as rules. The existing component references already contain stronger task and state guidance. No source or skill files were changed.

## File-by-file decisions

### 1. `data/tokens/global.tokens.json`

- **Evidence:** 95-line primitive token JSON defines blue/gray/red/green/yellow scales, spacing, font sizes/weights, radii, and durations. Its description says global primitives feed alias tokens.
- **Disposition:** No values or schema to incorporate. At most, the primitive-versus-alias distinction is an optional illustration.
- **Comparison:** `design-system.md` §5 already distinguishes primitives, semantic roles, and component-specific decisions conditionally, asks for value/source, theme/platform scope, consumers, lifecycle and constraints, and cautions against tokenizing one-off values. That guidance is clearer and more precise than this bare sample.
- **Worthwhile upgrade?** No. The file gives no semantic roles, consumer evidence, theme mappings, or validation. Do not assume these values are shipped or suitable, and do not mandate the particular scales or naming.

### 2. `docs/squad-overview.md`

- **Evidence:** 81 lines describe a squad mission, values, roles/headcount, ceremonies, target metrics, served squads, and cross-references. It asserts targets such as >85% system adoption and >80% WCAG AA compliance.
- **Disposition:** No incorporation into UXI guidance. This is local organizational context, not transferable product design guidance.
- **Comparison:** `SKILL.md` already directs work to follow project conventions and preserve scope. The design-system workflow focuses on the actual product, tasks, constraints, evidence, owners and applicable decisions, not a presumed team structure.
- **Worthwhile upgrade?** No. Roles, cadence, targets and team names are organization-specific and unsupported outside this snapshot. In particular, do not present WCAG compliance as an inferred metric or universal target.

### 3. `docs/workflow-guide.md`

- **Evidence:** 132 lines prescribe Request → Discovery → Definition → Design → Review → Handoff → QA → Launch → Learn, with phase durations, owners, gates, artifacts, estimates by complexity, and a “zero critical a11y issues” gate.
- **Disposition:** No incorporation of the phase sequence, fixed durations, role assignments, artifacts, or gates. The useful lifecycle idea is already covered in UXI at a more appropriate level.
- **Comparison:** `design-system.md` explicitly selects the smallest stage set needed, separates observed/proposed/implemented/validated, and tells when to inspect source/rendered UI, inventory, select work, define contracts, validate and govern. `SKILL.md` scales outputs to the request and doesn't force full discovery for small changes. These are more precise and avoid treating one squad process as universal.
- **Worthwhile upgrade?** No. Fixed time estimates and approvals have no evidence of fit for another team. The workflow's accessibility review gate does not specify criteria or evidence, whereas UXI's evaluation reference requires claim-specific criteria, methods, environments and limits. Keep launch/research steps only when the actual task calls for them.

### 4. `lib/components/accessibility-snippets.md`

- **Evidence:** 102 lines give examples for ARIA labels/live regions/landmarks, a JavaScript modal focus trap, keyboard-key table for tabs/menu/dialog/combobox/accordion, skip link, contrast ratios, and usage notes recommending keyboard testing, automation plus manual checks, and CI tests.
- **Disposition:** Do not copy the code recipes or key table as general rules. Retain only the broad topics as reminders, already represented in the current references.
- **Comparison:** `evaluation-and-validation.md` distinguishes normative WCAG from informative APG patterns, requires choosing applicable criteria and representative real test combinations, and warns that a role or automated scan alone proves neither accessibility nor conformance. `interaction-and-states.md` covers entry/operation/exit/return focus and recovery. This is substantially more precise.
- **Worthwhile upgrade?** No as written. The generic focus trap omits dialog lifecycle details such as initial focus choice, restoration and no-focusable-content handling; the keyboard table can mislead because composite patterns differ by implementation. The snippet's `role="menubar"`/`menuitem` example is not a safe default for ordinary site navigation. Contrast rows simplify WCAG's large-text and exception rules. UXI already routes custom widgets to APG and native controls first. No accessibility execution or conformance validation is claimed here.

### 5. `lib/components/component-anatomy-snippets.md`

- **Evidence:** 99 lines diagram button, card, input, modal/dialog and tooltip layers, then advise tokenized padding, consistent anatomy across variants, documented slots, visual hierarchy, content extremes, and screen-reader reading order.
- **Disposition:** No anatomy templates to incorporate. These can be illustrative prompts if a specific component specification needs them.
- **Comparison:** `design-system.md` §6 asks for purpose, semantic contract, inputs/outputs, behavior, states, responsive/accessibility needs, ownership and consumers; its family checklist scopes relevance rather than imposing a component catalog. This is more useful than a fixed layer diagram.
- **Worthwhile upgrade?** No. The snippet is visual/structural and does not define component behavior or semantics. Several rules are too broad: elevation is not inherent to every button, and header > body > actions is not a universal hierarchy. Existing UXI covers component contract and context more clearly.

### 6. `lib/components/data-display-snippets.md`

- **Evidence:** 118 lines show a sortable table, metric card, badges/removable tag, avatar group, description list, and empty state, with advice about mobile horizontal scroll, table scopes, trend display, contrast and alt text.
- **Disposition:** No code or fixed recipes to incorporate. The examples identify relevant component families and concerns but the current data-grid guidance is stronger.
- **Comparison:** `collections-and-data-grids.md` differentiates semantic tables from interactive grids, chooses representation from task/data, and covers loading/empty/filtered/partial/error/stale/permission/overflow states, sorting, selection scope, pagination, virtualization and responsive/accessibility checks. `design-system.md` scopes families to user need. Those references are more precise than the static snippets.
- **Worthwhile upgrade?** No. The source examples can invite inappropriate assumptions: horizontal scrolling is not always the right small-screen treatment; trends should not be added merely because historical data exists; image alt depends on purpose/context; and an `aria-label` on a wrapper does not by itself define a sound group. Do not treat examples as verified implementation or accessibility evidence.

### 7. `lib/components/feedback-component-snippets.md`

- **Evidence:** 96 lines cover alert, toast/snackbar, progress bar, skeleton and banner, with severity variants, auto-dismiss 5–8 seconds, maximum three toasts, position by viewport, undo action, live-region guidance and persistence/dismissal notes.
- **Disposition:** No timing, count, placement or markup rules to incorporate. Topic coverage is already present in the UXI feedback and interaction references.
- **Comparison:** `feedback-notifications-onboarding.md` selects patterns by task and urgency, distinguishes transient from persistent status, discusses grouping, timing, interruption, focus, recovery, duplicate announcements and actual-state validation. `interaction-and-states.md` distinguishes queued/processing/succeeded/failed/unknown/reconciled only when supported by the service contract. This is clearer and more precise than fixed toast recipes.
- **Worthwhile upgrade?** No. Fixed timeout and stack limits are context-dependent; `role="alert"` should not be the generic alert recipe, as the current reference explains. The sample progress markup assumes determinate progress. Do not treat sample markup as validated behavior.

### 8. `lib/components/form-component-snippets.md`

- **Evidence:** 112 lines show a validated email field, select, checkbox group, switch, and vertical/inline layouts. Notes cover visible labels, fieldsets, inline errors, autocomplete, submit policy, and blur validation.
- **Disposition:** No code or validation timing rules to incorporate. The patterns are covered, with important qualifications, in UXI's input reference.
- **Comparison:** `inputs-and-forms.md` distinguishes text/select/combobox, checkbox/radio, immediate switch vs staged checkbox, file upload, date input and textarea; it covers labels, required data, error summary, focus, preserved entry, responsive/accessibility support, server failures and realistic validation. It advises validation when helpful without interrupting entry and cautions against errors on every keystroke. More precise than the snippet's blanket “validate on blur.”
- **Worthwhile upgrade?** No. The source's “disable submit while invalid OR show errors on submit” conflates alternatives and can block correction/discovery; use the product's actual validation contract. A native checkbox generally should not be given `role="switch"` plus a manually supplied `aria-checked` unless the implementation requires and maintains that state. UXI's native-control-first guidance is safer. Do not claim form testing occurred.

## Review boundary

This is a document-only assessment of the eight named full-read files. It does not execute snippets, validate token JSON/schema, inspect rendered components, run accessibility tools, or establish that squad roles, targets, examples, values, or behaviors exist in a product. No accessibility validation or implementation claim is made.
