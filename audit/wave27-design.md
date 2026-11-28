# Wave 27 design squad source review

## Scope and method

Reviewed in exact inventory order the eight Markdown documents in the pinned snapshot at `work/aiox-source/squads-filtered/design-squad-sav/`. Compared their complete contents with the UXI skill, especially `references/workflows/design-system.md`, plus the navigation/overlays, feedback/onboarding, interaction/states, and visual systems references. This is a document-only comparison. No snippets were executed and no runtime, rendering, keyboard, screen-reader, contrast, or other accessibility validation is claimed.

**Overall:** UXI is clearer and more precise on decisions, boundaries, state contracts, and evidence limits. The source's better details are concrete examples or pattern distinctions, not stronger general rules. Keep only these bounded candidate additions: preserve the distinction between search-empty and filter-empty (file 5); the bulk-action example with explicit count and outcome (file 4); and the layout stack/grid snippets as illustrative examples where UXI lacks ready-to-adapt examples (file 1). These are optional examples, not new universal requirements.

## Per-file findings

### 1. `lib/components/layout-component-snippets.md`

**Evidence:** Source lines 9–29 show a 12-column grid changing to four columns at a fixed 768px breakpoint; lines 31–49 demonstrate vertical/horizontal stacks with gap tokens; lines 51–63 show a centered max-width container; lines 107–127 recommend Grid for page layout, Flexbox for component alignment, tokenized gaps, inline padding, and real content.

**Decision:** UXI remains clearer for design-system guidance. `design-system.md` lines 48, 93–96 require relevant layout foundations, responsive/reflow and long-content behavior as contract considerations, while `visual-systems-and-engineering.md` treats layout as content- and context-dependent. Source's snippets are useful illustrative starting points but hard-code a 12-to-4-column structure and 768px breakpoint without product evidence. The admonition to always use a spacing token is too absolute if the system has no suitable token or a local exception is justified.

**Better detail / useful addition:** The stack examples express composition clearly. Could add one short illustrative Grid/Stack example to UXI reference material, labeled as a sketch and explicitly adaptable to content, supported breakpoints, and product tokens. Do not adopt the example's fixed breakpoint or column counts as guidance.

### 2. `lib/components/navigation-component-snippets.md`

**Evidence:** Source lines 9–28 include tab roles, selected state, controls, IDs, and a tab panel; lines 31–43 mark breadcrumb current location; lines 47–88 show primary/side/bottom navigation and current-page links; lines 90–103 present pagination with labels and current page. Usage notes at lines 107–112 set a 3–5 bottom-nav item rule, say breadcrumbs are essential at 3+ hierarchy levels, and recommend arrow keys for tabs.

**Decision:** UXI is clearer and more precise. `navigation-and-overlays.md` lines 7, 13–21 and 25–30 grounds navigation in task vocabulary, native link behavior, focus, keyboard model and responsive needs. The snippets omit a tab keyboard interaction contract (automatic/manual activation, orientation, focus movement, panel tab stop and hidden inactive panels); the blanket 3–5 and 3+ thresholds lack task/platform qualification. The design-system workflow lines 91–98 calls for semantics, states, keyboard, focus, and responsive behavior in a component contract.

**Better detail / useful addition:** Source's examples make current-location semantics tangible (`aria-current="page"`) and distinguish links from controls through markup. UXI already covers those principles; no new general rule recommended. If an implementation example is added later, state that tab markup alone does not specify the keyboard behavior.

### 3. `lib/components/token-snippets.md`

**Evidence:** Source lines 9–27 apply semantic colors, type, spacing, and elevation; lines 29–33 require semantic tokens and enumerate visual states; lines 36–52 label a 4px spacing base and map values to token names; lines 58–76 assign fixed elevation tiers to UI types; lines 95–100 say tokens are the only source of truth, reject magic values, and suggest creating a token when a value is missing.

**Decision:** UXI is substantially more precise. `design-system.md` lines 78–84 requires observed values, distinguishes primitive/semantic/component decisions, documents token scope, consumers, lifecycle and constraints, and explicitly cautions against tokenizing one-off values, arbitrary fallbacks, or requiring token adoption without need. The source presents a 4px scale and fixed elevation mapping as if canonical, and “create a token before hard-coding” can turn every exception into system vocabulary. Its color example includes default/hover/disabled but does not show focus or active selectors despite naming those states in prose.

**Better detail / useful addition:** No general addition needed. Its concise property-to-token snippets may help as examples, but only when each token name and value is known to exist in the target system. UXI's current lifecycle and semantic mapping guidance is better.

### 4. `lib/patterns/confirmation-patterns.md`

**Evidence:** Source lines 9–29 illustrates a named destructive action with object and consequence; lines 31–51 proposes typed confirmation for organizations, actions affecting others, and non-undoable actions; lines 53–73 recommends undo and gives an inline double-click pattern that reverts after 3 seconds; lines 75–98 gives a counted bulk archive example and a severity ladder from undo through modal/input/cooldown.

**Decision:** UXI is clearer and safer in scope. `interaction-and-states.md` says to prefer reversibility/undo when truthful and avoid repeated confirmations used to compensate for unclear design; it explains that WCAG 2.2 does not require a typed confirmation phrase. `navigation-and-overlays.md` gives modal focus and dismissal expectations. Source's severity ladder, typed phrase, and cooldown rule are unsupported as universal thresholds; the inline double-click timeout can expire while the user is acting and may be hard to discover. The source's modal sketch is useful content-wise but lacks interaction contract details.

**Better detail / useful addition:** The bulk example (source lines 75–87) names quantity, result, and reversibility, which is a useful copy example. Could add as an example, without making modal confirmation the default for bulk actions. No severity ladder or forced confirmation-input recommendation.

### 5. `lib/patterns/empty-state-patterns.md`

**Evidence:** Source lines 9–29 illustrates first-use state and recommends a single CTA/illustration; lines 31–60 separate search no-results from filtered no-results and give different corrective actions; lines 62–76 shows an error state with retry; lines 78–91 shows permission-denied with access request; lines 93–101 summarizes illustration/title/description/CTA as common traits.

**Decision:** UXI's guidance is clearer and more precise. `feedback-notifications-onboarding.md` lines 7–16 distinguishes empty states from errors and onboarding, says not to add a large illustration if concise text suffices, and limits onboarding to evidenced prerequisites. `interaction-and-states.md` says offer an empty-state action only when the user can actually take it and do not invent causes or promises. Source usefully separates search-empty from filter-empty, but classifies errors and permission denial under “empty state” and overgeneralizes illustration and a single CTA.

**Better detail / useful addition:** Retain the search-empty/filter-empty distinction and tailored recovery: spelling/broader query vs clearing filters (source lines 31–60). It can make UXI's “keep filters visible and offer reset” example more explicit. Keep error, loading, and permission states separately classified by actual cause and available action.

### 6. `lib/patterns/error-message-patterns.md`

**Evidence:** Source lines 9–29 pairs a field label/input with `aria-invalid`/`aria-describedby` and gives specific correction copy; lines 31–49 provides linked form summary and focus guidance; lines 51–67 proposes a system-error page; lines 69–77 suggests a persistent network toast and specific offline-save promise; lines 79–87 addresses permission messages and prohibits HTTP status details.

**Decision:** UXI is more precise. `interaction-and-states.md` requires truthful cause and next action, preserving form data, and distinguishing invalid input from service unavailability; `feedback-notifications-onboarding.md` lines 9–12 distinguishes inline validation, summary, transient toast, and persistent banner. Source's specific “will be saved when reconnected” promise is valid only if the service actually queues/preserves edits; “we are aware and working” likewise must be known. `role="alert"` for every inline validation example risks over-announcement; timing and focus behavior should depend on urgency/context. Source's 5+ field threshold is not grounded as a universal cutoff.

**Better detail / useful addition:** The linked error-summary example is a concrete, helpful illustration for long forms; UXI already captures the decision and recovery pattern. No new general rule recommended. Preserve the caveat that status codes/technical detail should be translated into task-relevant language, while not hiding actionable information where appropriate.

### 7. `lib/patterns/loading-patterns.md`

**Evidence:** Source lines 9–31 describes skeletons and prescribes a 3–5 second maximum; lines 33–43 shows a status spinner and a less-than-3-second use; lines 45–57 gives progress examples; lines 59–73 describes optimistic UI and rollback; lines 75–91 describes infinite-scroll triggering and image placeholders; lines 95–100 maps fixed elapsed-time bands to patterns and says to always prefer skeletons for pages.

**Decision:** UXI is more precise. `feedback-notifications-onboarding.md` lines 14, 20, 37–43 and `interaction-and-states.md` distinguish queued/running/success/failure/unknown and recommend meaningful progress without inventing percentages, truthful recovery, and avoiding duplicate announcements. The fixed timing bands, 3–5 second skeleton cutoff, “always prefer skeleton,” and guarantee-like optimistic rollback are overgeneralized; choice depends on task, duration, layout stability, measurable progress, and whether a failed request can be reconciled. The source does not specify reduced-motion handling for pulse/wave.

**Better detail / useful addition:** The distinction among skeleton, determinate progress, optimistic update, lazy loading, and image placeholder is a useful taxonomy (source lines 9–91); UXI discusses these concerns across interaction and feedback references. No timing thresholds should be added. If expanded, use examples with explicit retry, cancellation, unknown outcome, and motion considerations only where relevant.

### 8. `lib/patterns/onboarding-patterns.md`

**Evidence:** Source lines 9–25 illustrates a welcome screen; lines 27–43 shows a setup checklist; lines 45–62 specifies a tooltip tour with maximum five steps, skip control, spotlight, and non-blocking behavior; lines 64–76 proposes progressive profiling by fixed elapsed time; lines 78–89 lists hover tooltips, coach marks, inline tips, and video; lines 91–99 claims learning-style coverage and suggests measuring step completion.

**Decision:** UXI is more precise and user-centered. `feedback-notifications-onboarding.md` lines 16, 31–35 says add guidance only for real prerequisites, use in-context help where it resolves uncertainty, and make staged setup skippable/resumable when safe with progress and a way back. The source's five-step cap and time-based data collection are arbitrary; a hover-only teaching trigger excludes touch/keyboard; “different learning styles” is an unsupported basis for prescribing formats; completion rate alone does not establish value. `design-system.md` lines 68–76 also calls for evidence and actual task value before choosing a pattern.

**Better detail / useful addition:** The checklist makes progress and next action visible, a useful concrete pattern example, but UXI already recommends progress and a way back when staging is helpful. No additional general rule recommended; do not add a universal step limit or profiling schedule.

## Document-only limits

This review establishes only what these Markdown documents say and how that compares with current UXI text. It does not establish that the source snippets compile, render, work with assistive technology, meet WCAG, fit any particular product, or have been validated with users. Suggestions above are editorial candidates only.

## Reconciliation and incorporation

Two narrowly scoped details were incorporated after checking the current references: `references/components/search-and-filtering.md` now distinguishes no results from a query versus filters and gives a recovery action for each, without promising unsupported typo tolerance; `references/components/collections-and-data-grids.md` now illustrates making bulk-action count/outcome explicit and offering undo only when reversal is supported. The layout snippets were not imported because the existing visual/layout guidance already covers responsive composition without turning example breakpoints or grids into defaults. Other topic guidance was already more precise in UXI.

Validation run after these edits: `scripts/validate_skill.py` passed, and `git diff --check` passed. No snippets were executed and no product/runtime/accessibility validation is claimed.
