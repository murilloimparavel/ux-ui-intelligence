# Wave 43 design review

## Scope and comparison basis

Reviewed exactly the eight requested snapshots under `work/aiox-source/squads-filtered/design-squad-sav/`. Scripts were treated as documentation only and were not executed. Compared against the current `ux-ui-intelligence` skill, especially `references/INDEX.md`, `components/forms-settings-and-permissions.md`, `foundations/visual-systems-and-engineering.md`, `foundations/evaluation-and-validation.md`, and `workflows/design-system.md`.

Dates, standards versions, dependency/API capabilities, thresholds, and example automation arrangements stated in snapshots are source claims only and were not independently verified. Decisions below concern whether the UXI workflow should absorb the material, not whether a described tool works.

## File decisions

### 1. `reference/ui-patterns/settings-and-preferences-patterns.md`

**Evidence:** §§ “Settings Organization,” “Smart Defaults,” and “Progressive Disclosure” (lines 24–37) advise grouping by domain, defaults informed by usage, and progressive disclosure. § “Immediate vs. Explicit Save” (39–42) distinguishes immediate preference changes from multi-field explicit save. § “Dangerous Settings” and “Application to Design Squad” (44–58) recommend warnings, extra confirmation, and reversal for high-impact settings; the application section also suggests a fixed search threshold of about 20 settings and friction for destructive actions.

**Comparison:** UXI’s forms/settings reference already says to group by user goal and consequence, make value/scope/effect clear, and distinguish low-risk immediate preferences from high-impact changes; its autosave decision route and settings states are more precise. The design-system and shared rules add recovery, permission limits, and avoid blanket confirmation steps. The snapshot’s heuristic search cutoff (“~20”), universal common/advanced split, default-frequency rationale, and visual red danger-zone prescription overstate context-free rules; UXI’s task- and evidence-led framing is clearer.

**Decision:** No workflow addition. Existing UXI guidance covers the useful core; the numeric search cutoff and prescribed danger-zone styling should not be imported.

### 2. `scripts/a11y/contrast-scan.md`

**Evidence:** §§ 1–5 (26–101) describe extracting foreground/background pairs, classifying ratios, generating fixes, mapping violations to tokens, and reporting. It calls out computed colors, font size, selectors, gradients/overlays (36–40), and a separate dark-mode scan and manual review for image/gradient edge cases (132–139).

**Comparison:** UXI evaluation already routes contrast checks to actual rendered foreground/background pairs, relevant states, meaningful icons/boundaries, compositing/transparency, exceptions, and exact criteria 1.4.3/1.4.11. Systems guidance says validate actual states. This is more precise than an automatic pair extractor. The source’s ratio thresholds broadly resemble familiar criteria, but text-size definitions and WCAG 2.2 accuracy are unverified here. Automatic “closest palette” correction and a zero-token-violation blocking rule are not safe universal policy: context, exceptions, token role, and actual rendered state need review.

**Decision:** No workflow addition. Useful scan/report stages are implementation detail and UXI already requires automated plus manual, state-specific assessment without treating a scan as conformance.

### 3. `scripts/a11y/focus-order-validator.md`

**Evidence:** §§ 1–5 (31–103) document expected sequences, Tab capture, comparison, issue categories, and reporting. The sample spec (35–49) asserts one precise order. “Automation Notes” (144–151) makes release-blocking rules, requires designer-authored expected order, and acknowledges no real screen-reader testing and dynamic-content limitations.

**Comparison:** UXI calls for keyboard sequence and focus checks, and evaluation details entry, movement, exit, visibility, and return in representative tasks and AT combinations. That is more careful than asserting one page-wide expected order: focus should be judged against task, DOM/visual relationships, and widget pattern, not a design-authored sequence alone. The source correctly identifies positive tabindex, skipped controls, visible indicators, and dynamic content as concerns, but treats “modal-trap” without enough context; dialogs often need contained focus while open, with escape/return behavior tested against the interaction contract.

**Decision:** No workflow addition. Existing UXI is more precise about contextual keyboard review and test limits. Do not adopt hard-coded release blockers or universal handoff specs.

### 4. `scripts/a11y/run-axe-audit.md`

**Evidence:** Purpose and steps (6–108) frame automated axe scanning across URLs, diffing, reporting, and ticket creation. The example output gives a 78/100 score (114–143). Notes (147–155) propose weekly scans, a zero-critical build threshold, and acknowledge automation does not detect contextual issues.

**Comparison:** UXI evaluation explicitly says automated accessibility scans are not full conformance, criteria must be selected for the actual task and states, and findings should record method, environment, and limits. That is materially more precise than a percentage compliance score or generic “WCAG 2.2 AA” scan. The stated axe coverage percentage, package versions, score, and CI policy are unverified and should not be repeated as facts. Automated results can seed review, but ticket generation and blocking thresholds require project governance and severity/context validation.

**Decision:** No workflow addition. Current accessibility evaluation route already covers automation, manual keyboard/AT review, criteria, and narrow claims. Avoid the score and blanket thresholds.

### 5. `scripts/figma/component-inventory-export.md`

**Evidence:** Purpose (6–11), extraction/enrichment/reporting steps (30–90), and output (94–110) propose an inventory with variants, library, usage count, modification date, documentation, and status. It calls unused items “candidates for deprecation” (71–73, 107).

**Comparison:** UXI design-system workflow already provides a traceable lifecycle-labelled inventory and says to check usage and provide a migration path before deprecation. It also warns that adoption/counts alone do not establish quality and that the inventory should be only as broad as necessary. The source’s Figma Analytics API and its data fields are unverified. Zero measured use is a prompt for investigation, not sufficient deprecation evidence.

**Decision:** No workflow addition. UXI’s inventory lifecycle and deprecation safeguards are clearer and broader; no need to prescribe Figma export or usage analytics.

### 6. `scripts/figma/export-tokens.md`

**Evidence:** Steps (32–114) describe three extraction routes, transformation into primitive/semantic/component layers, Style Dictionary builds, validation/diff, then commit and push. It presents output formats for web, iOS, and Android (117–143), plus pipeline claims (145–153).

**Comparison:** UXI systems guidance already distinguishes primitive and semantic roles, asks for value/source, theme/platform scope, consumers, lifecycle, constraints, and migration notes, and says to use an exchange format only when interoperability requires it. It specifically cautions that the W3C Design Tokens CG report is not a mandate and directs implementers to current official docs for implementation-specific syntax. The source is a useful example of potential stages but assumes a Figma-to-code architecture, global tool/version, token schema, branches, and automation that may not exist. All tool/version/API claims are unverified.

**Decision:** No workflow addition. Existing workflow better separates product need, mapping/governance, validation, compatibility, and authorization; source pipeline is stack-specific.

### 7. `scripts/figma/library-healthcheck.md`

**Evidence:** Config and rules (18–34) propose lint checks for naming, descriptions, layout, styles, variables, and detached instances. Steps (39–88) fetch, lint, report, and trend. Output and notes (91–131) introduce a 0–100 health score and arbitrary alert/block thresholds.

**Comparison:** UXI provides audit questions for purpose, meaningful variants, alignment, accessibility, responsiveness, and documentation, while warning against fixed component-count/coverage targets and averages as proof of quality. Several lint rules may be useful prompts in a given library, but absolute “no absolute positioning,” “auto-layout preferred,” and scoring/blocking policies can reject legitimate designs. Rules need product/design-system context and evidence. The Figma API tree-depth capability and automation are unverified.

**Decision:** No workflow addition. The existing audit questions are more context-sensitive; do not import score thresholds or unconditional lint rules.

### 8. `scripts/figma/screenshot-generator.md`

**Evidence:** Steps (28–96) describe frame manifests, API exports, processing, visual diffs, publishing, and doc-reference updates. It proposes a 0.1 diff threshold and universal archive/CDN/cleanup arrangements (70–96, 135–142). It notes Figma request limits (139).

**Comparison:** UXI validation already treats visual diffs as prompts, recommends representative high-risk variants/consumers, stable rendering environments, intentional-change review, and approved baselines. It explicitly says pixel diffs do not establish functional or accessibility correctness. This is stronger than a fixed threshold and bulk-export pipeline. Tool/API limits, 500MB estimate, hosting, and retention behavior are unverified. Publication and documentation updates are separate consequential actions and are not part of a generic screenshot validation workflow.

**Decision:** No workflow addition. UXI already captures the useful visual-regression method while avoiding universal thresholds and unnecessary tooling.

## Overall disposition

None of the eight files warrants a new UXI workflow addition. The pattern reference has a few useful reminders but overlaps existing guidance; the seven scripts describe a particular, unverified toolchain and operational policy. UXI’s current references are more precise about task/context, evidence, lifecycle, accessibility limitations, scoped validation, reversibility, and avoiding false conformance or quality claims. No files were edited except this report.

## Reconciliation with current UXI

No changes were warranted. The UXI design-system workflow already covers the useful tool-independent contract (inventory, source/version, ownership, mapping, migration, representative consumers and validation), while accessibility references explicitly reject score-based conformance and universal automation thresholds. Snapshot scripts were not run and tool/API behavior remains unverified.
