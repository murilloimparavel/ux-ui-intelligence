# Wave 42 design patterns review

## Scope and method

Reviewed exactly the next eight complete pinned snapshot files in `work/aiox-source/squads-filtered/design-squad-sav/reference/ui-patterns/`: `empty-states-patterns.md`, `forms-and-validation-patterns.md`, `modal-and-overlay-patterns.md`, `navigation-patterns.md`, `notifications-and-alerts-patterns.md`, `onboarding-patterns.md`, `pricing-and-plans-patterns.md`, and `search-and-filter-patterns.md`. Compared them to the current UXI references, especially component families `feedback-notifications-onboarding.md`, `forms-settings-and-permissions.md`, `inputs-and-forms.md`, `navigation-and-overlays.md`, `navigation-menus-and-command.md`, and `search-and-filtering.md`, plus decisions `modal-drawer-page.md`, `forms-and-permissions.md`, and `search-vs-browse.md`.

Snapshot statements and vendor examples are treated as unverified, not as research evidence. This is a document-only review; no source or UXI reference files were edited.

## Per-file findings

### `empty-states-patterns.md`

- **Evidence:** Distinguishes first-use, no-results, error, and completion states; recommends a contextual message and forward action. Its “never only no result” and “every empty state” imperatives overstate the case. Completion states are included, but there is no guidance for loading, partial data, permissions, offline, or recovery boundaries.
- **Disposition:** No new UXI content needed. Existing `feedback-notifications-onboarding.md` already differentiates first-use, filtered-empty, and genuinely empty states, says a concise message may suffice, and warns against implying unsupported typo tolerance or broader search.
- **Comparison:** UXI is more precise about cause and next action, distinguishing no data from no matches and retaining active filters/query. The snapshot's template requiring illustration, title, description, primary and secondary CTA can overbuild simple states.
- **Useful detail:** None. A useful implementation check is to identify the cause and preserve relevant criteria, already captured in UXI.

### `forms-and-validation-patterns.md`

- **Evidence:** Recommends top-aligned labels as default, live validation on blur/input, error summaries, correct mobile input types, and multi-step forms above seven fields. It labels inline validation “obrigatória” for all constrained fields and asserts particular conversion and error-reduction effects without sources or contextual evidence.
- **Disposition:** Reject fixed threshold and universal requirements. No net-new rule. UXI `inputs-and-forms.md` already says validate when correction is useful and not disruptive, avoid every-keystroke errors, preserve data, and choose one page versus steps from task phases, dependencies, scanability, and recovery.
- **Comparison:** UXI is substantially clearer and more technically actionable: label/hint/error associations, focus and error-summary behavior, server versus field errors, retained values, keyboard/screen-reader checks, and explicit persistence at step boundaries. Snapshot's “>7” cutoff and mandatory inline validation are less precise.
- **Useful detail:** Input-type examples are useful but covered in UXI's control-specific choices. Do not copy its categorical claim that a keyboard type alone reduces errors significantly.

### `modal-and-overlay-patterns.md`

- **Evidence:** Describes modal, drawer, bottom sheet, popover and tooltip, including focus, Escape, and dismissal. It states focus trap is mandatory, all overlays should close through X/Escape/backdrop, nested overlays must never occur, and mobile should prefer bottom sheets.
- **Disposition:** No new UXI addition. Reject universal surface/dismissal rules. UXI `navigation-and-overlays.md` already conditions modal semantics and focus containment on actual modality, preserves explicit close paths, and says outside click cannot be the only exit. `modal-drawer-page.md` makes surface choice task-dependent.
- **Comparison:** UXI is more precise on modal versus nonmodal semantics, background interaction, initial/return focus, long structured dialogs, mobile full-screen conversion, and unsaved state. Snapshot's blanket “Drawer > modal” and “bottom sheet is the mobile modal” conceal trade-offs.
- **Useful detail:** The distinction between a noninteractive tooltip and interactive popover is useful; retain only insofar as a component API needs it. Avoid imposing bottom-sheet gestures or backdrop dismissal where they conflict with task/platform behavior.

### `navigation-patterns.md`

- **Evidence:** Catalogs nav bars, sidebars, breadcrumbs, tabs, mega menus; claims nav bars suit 3–7 items and more than seven is a reason to avoid, then separately invokes Miller's 7±2 rule. Recommends multiple pathways, minimizing clicks, and WCAG AA 4.5:1 for all navigation text.
- **Disposition:** No new general navigation pattern. Reject universal item-count and click-depth rules. UXI has more useful criteria in `navigation-menus-and-command.md`: preserve ordinary link semantics, use tabs for peer views, don't turn navigation into ARIA menus, and test actual task findability.
- **Comparison:** Snapshot has a broad taxonomy and simple anatomy, but its scenario table treats device and count as prescriptive. UXI is more precise about semantic purpose, keyboard model, focus, responsive behavior, command scope, and route/state continuity. Contrast requirements depend on text size and applicable WCAG criterion; 4.5:1 is not universal.
- **Useful detail:** Breadcrumb variants and persistent/local/contextual/utility navigation can help inventory an existing IA, but do not add requirements beyond a product's actual hierarchy and user tasks.

### `notifications-and-alerts-patterns.md`

- **Evidence:** Maps alert/warning/info/success to red/yellow/blue/green; maps critical to modal, important to banner, info to toast; recommends success auto-dismiss and errors persistent. It sets a five-second minimum toast and universal preference controls/channel management.
- **Disposition:** No new UXI addition. Reject fixed color/urgency mapping, modal for all critical events, and blanket timer/preference rules. UXI `feedback-notifications-onboarding.md` already chooses mechanism from urgency, consequence of missing, persistence, focus movement and recovery; it explicitly cautions against assuming `role="alert"` for every toast/banner.
- **Comparison:** UXI is much more precise about transient versus durable state, asynchronous progress, grouped events, live-region politeness, duplicate announcements, focus obscuring, retry and stable confirmation. Snapshot's taxonomy is easy to scan but conflates severity with presentation and color.
- **Useful detail:** The distinction between contextual inline feedback, transient toast, persistent banner, and blocking decision is useful, but already present in UXI with stronger decision criteria. Preference settings are a product decision, not a universal component requirement.

### `onboarding-patterns.md`

- **Evidence:** Catalogs welcome flows, tooltips, coach marks and progressive disclosure; says all onboarding must be skippable, welcome flows must be 3–5 screens maximum, and recommends personalization, gamification and celebration. Accessibility checklist includes focus trap for coach marks.
- **Disposition:** No new UXI content needed. UXI `feedback-notifications-onboarding.md` already selects onboarding only when guidance solves an actual prerequisite/task problem, prefers contextual help/defaults/examples when sufficient, and supports skippable or resumable staged setup when safe.
- **Comparison:** Snapshot is a useful pattern inventory with anatomy examples, but broad “always” rules lack evidence and fail to distinguish optional help from required setup. UXI more clearly frames interruption, timing, durable progress and the “no added guidance” case. A coach mark needs focus containment only if it is genuinely modal.
- **Useful detail:** Revisiting help and preserving progress are concrete product capabilities worth considering where a tour/setup is justified. Fixed 3–5 screen limits, gamification and celebration do not belong as universal guidance.

### `pricing-and-plans-patterns.md`

- **Evidence:** Claims three tiers are the “sweet spot,” the middle tier should be the target, anchors guide choice, annual default should follow LTV goals, and trust signals near CTA increase conversion. Suggests downgrade alternatives and frictionless upgrade. No data, vendor sources, jurisdiction, or ethical analysis supports the commercial/behavioral claims.
- **Disposition:** No UXI addition. This is specialized pricing/conversion strategy, not a reusable product-interface component rule. Do not import tier counts, default billing period, anchoring prescription, or asserted conversion impacts.
- **Comparison:** UXI currently has no pricing-specific family in this reference set; its broader `visual-ui.md` and `brand-to-interface.md` guidance supports clear offer facts, evidence, terms, and next step, but does not establish pricing experiments or conversion claims. Snapshot's advice is clear but assumes a particular SaaS funnel and business goal.
- **Useful detail:** Make plan differences, billing cadence, total cost/discount conditions, and downgrade/cancellation consequences understandable before commitment. This is a potential focused UXI addition only if pricing pages enter scope; keep it task- and jurisdiction-aware, without optimizing dark patterns.

### `search-and-filter-patterns.md`

- **Evidence:** Covers global/scoped/inline search, autocomplete, filter variants, visible chips, result count, no-results recovery, saved searches and mobile filter modals. Calls chips the “industry standard,” says autocomplete significantly reduces effort, and says sidebars do not work on mobile. Recommends skeleton/progressive loading without stating conditions.
- **Disposition:** No new UXI content needed. Reject vendor/industry universals and blanket mobile prescriptions. UXI `search-and-filtering.md` already covers scoped search, conditional autocomplete, facets, advanced builder, saved views, live versus explicit apply, zero-match distinctions, server/client scope, stale results, stable ordering, URL sync, responsive filters and validation.
- **Comparison:** UXI is much clearer on search contract, authorization scope, distinguishable query versus filter causes, reliable counts, pagination reset, latency calibration, and avoiding duplicate search entry points. Snapshot's broad recommendation to offer search and filters for all styles may overbuild small bounded collections.
- **Useful detail:** Result highlighting and saved-search alerts can be considered for the relevant task, but only when implemented and beneficial. Do not promise typo tolerance or suggestions absent a verified search contract.

## Overall assessment

The snapshot set is a useful broad inventory, but most recommendations already exist in UXI in more conditional, testable form. Its recurring weaknesses are fixed numeric cutoffs, universal requirements, unexplained behavioral/conversion claims, and presentation prescriptions detached from task risk, platform, or interaction semantics. The only plausible future UXI scope extension is a dedicated pricing/plan comparison reference, limited to transparent plan and billing comprehension and cancellation/downgrade consequences. The remaining content should not be copied wholesale.

## Reconciliation and incorporation

Added one bounded prompt to the subscription/plan family in `references/workflows/design-system.md`: when comparing plans, make billing cadence, total cost, conditional discounts, and downgrade/cancellation consequences understandable before commitment. This complements the existing plan-limit/billing/cancellation coverage without importing tier counts, annual-billing defaults, pricing anchors, or conversion tactics. `scripts/validate_skill.py` and `git diff --check` passed after the edit.
