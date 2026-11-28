# Wave 44 design review

## Scope and comparison basis

Reviewed the eight requested Markdown files in the pinned `design-squad-sav` snapshot. They were treated as source documentation; no script was executed and no tool, version, API, or operational claim was independently validated. Compared them with the snapshot's `docs/workflow-guide.md`, `docs/design-system-governance.md`, `docs/contribution-guide.md`, `docs/handoff-standards.md`, and the current UXI skill, especially `references/workflows/validate-and-report.md`, `references/workflows/design-system.md`, `references/foundations/evaluation-and-validation.md`, `references/foundations/visual-systems-and-engineering.md`, and `references/INDEX.md`.

For each file, “source” means the snapshot's suggested process, not an established UXI recommendation. UXI is more explicit about task/context, evidence, lifecycle, limitations, and separating inspection from user validation. Overall, none requires a workflow addition. The material can serve as locally adapted examples, but it should not be promoted as universal tooling or policy.

## File decisions

### 1. `scripts/qa/checklist-runner.md`

**Evidence:** “Steps” 1–5 (lines 23–117) define JSON checks, automated/manual/semi-automated criteria, token scans, reports, and trend storage. “Expected Output” (119–151) assigns severity and suggests fixes. “Automation Notes” (153–174) suggests PR/pre-release cadence, a post-deploy staging CI step, and ticket integrations.

**Decision:** No workflow addition. The sequence is understandable as a source-side example, but UXI's `validate-and-report` is clearer about defining the decision, risk, neutral criteria, evidence, privacy/instrumentation limits, and reporting confidence. The source's “critical/major/minor” labels and example percentage can be mistaken for a quality score; an automated rule or severity label needs task-specific criteria and human review. It does not describe how to scope the tested route/state or represent inaccessible/unavailable checks in the result. UXI already supplies these distinctions; this missing result framing is not a separate workflow gap.

**Clarity/precision:** Clear operational outline, imprecise as a general QA policy. Automated presence checks cannot establish contextual usability or accessibility, and the source does not consistently distinguish a detected condition from a validated finding. No new workflow detail is genuinely missing from UXI.

### 2. `scripts/qa/screenshot-regression.md`

**Evidence:** “Steps” 1–6 (lines 23–120) cover viewport config, captures, baseline creation, comparison, diff review, and baseline update. “Automation Notes” (122–154) suggest PR triggers, a 1% diff threshold, environment/font stabilization, dynamic-content masking, and designer approval.

**Decision:** No workflow addition. UXI's visual-systems and validation references already call for representative route/state coverage, stable environment, review of intentional changes, and treating diffs as prompts rather than proof of functional or accessible correctness. The source gives useful implementation-shaped stages but its fixed threshold and “first execution” baseline path need project-specific review and baseline ownership; an unreviewed first capture is not evidence of approval.

**Clarity/precision:** Steps are easy to follow, but the source blurs baseline generation and baseline approval and gives a threshold as though generally suitable. It omits explicit capture scope/state and environment/revision metadata from the resulting report. Those are useful report fields, but UXI's existing evidence and validation protocol already cover them; no separate workflow detail is missing.

### 3. `scripts/qa/token-sync-validator.md`

**Evidence:** “Steps” 1–5 (lines 22–99) extract Figma and code values, compare with per-type tolerances, categorize missing/mismatched names and values, and report. The expected action items (101–127) assume Figma is authoritative and suggest exporting, deleting, or resolving conflicts. “Automation Notes” (129–139) propose daily/PR runs, divergence alerts, and blocking semantic-token releases.

**Decision:** No workflow addition. UXI's design-system workflow already requires source/role, consumers, lifecycle, evidence, migration, and review before consolidation; it explicitly cautions that similar values can have different semantic roles. The source's global “Figma source of truth” and blanket missing-token remedies are not safe governance defaults. A diff is diagnostic evidence, not an instruction to copy, delete, or block.

**Clarity/precision:** The comparison and issue categories are clear as a conceptual pipeline. The governance claims are too broad: there can be multiple platform outputs, aliases, generated values, or exceptions, and zero/percentage drift alone does not establish health. Its most valuable missing operational field would be provenance (which revision/export/platform and mapping were compared), but UXI's traceable inventory/evidence guidance already provides that; no new workflow detail is warranted.

### 4. `scripts/reporting/monthly-ds-release-notes.md`

**Evidence:** “Steps” 1–6 (lines 27–122) combine Git, GitHub, and Figma changes, categorize them, draft notes, add screenshots, and publish to wiki/Slack. The output (124–165) includes new/changed/fixed/deprecated/breaking sections, consumer action, migration, and counts. “Automation Notes” (167–177) says draft then review/archive.

**Decision:** No workflow addition. This aligns with snapshot governance: `docs/design-system-governance.md` (lines 19–64) defines lifecycle and requires a migration guide before deprecation; versioning and approval are also covered. UXI's design-system workflow requires ownership, lifecycle, compatibility, migration, and evidence. The file is a coherent source-side reporting recipe but publication integrations and cadence are local operations, not UXI workflow gaps.

**Clarity/precision:** The consumer-facing sections are useful and clearer than a raw changelog. It does not define how to reconcile conflicting or incomplete sources, validate generated claims/screenshots, or mark uncertain entries. The governance/review stage is mentioned, but reviewers and sign-off criteria are loosely described. UXI expects evidence and limits in handoffs, yet no new workflow is needed; recommend adapting the report template to distinguish confirmed, inferred, and consumer-actionable changes.

### 5. `scripts/reporting/quarterly-design-metrics.md`

**Evidence:** “Steps” 1–6 (lines 34–145) aggregate ticket, DS, accessibility, product, and research counts/scores into an executive report. The purpose (6–11) explicitly frames the report as demonstrating ROI and supporting investment/headcount. Output (147–205) compares deltas to targets and proposes priorities.

**Decision:** No workflow addition, but do not adopt its ROI framing or targets as evidence by themselves. Current UXI validation requires decision-linked evidence, method, limitations, confidence, and privacy/instrumentation context; the design-system workflow cautions against fixed coverage/component-count targets and false completeness claims. Snapshot `docs/research-standards.md` also asks to separate observation and interpretation. The source is clear about data categories but overstates causal attribution: “design impact” and before/after deltas do not by themselves show design caused a product change. Compliance/adoption scores need metric definitions and scope.

**Clarity/precision:** Good outline of possible sources, weak measurement semantics. It does not specify denominators, cohort/route coverage, attribution method, missingness, privacy constraints, or whether a metric is descriptive versus causal. UXI already calls for these limitations where decision-relevant; the genuine gap is source-side operationalization, not a missing UXI workflow. Add definitions and attribution/limits before using it for decisions.

### 6. `scripts/reporting/weekly-design-report.md`

**Evidence:** “Steps” 1–5 (lines 29–106) extract project-management and Figma activity, calculate delivery/lead-time/rework/DS-adoption metrics, then require manual highlights/context before posting/emailing. The example report structure is at lines 108–143.

**Decision:** No workflow addition. The source is a status-report recipe, and `docs/operating-system.md` already sets operational cadence while the UXI workflows keep reporting proportional to the decision. It is more precise than quarterly metrics about adding human context before publication, but counts of modified Figma files or points delivered are activity measures, not UX outcomes. No current UXI workflow promises weekly team reporting.

**Clarity/precision:** Clear headings and sequence, but definitions for “screens delivered,” “rework,” and “DS adoption” are absent, as are coverage and privacy limits. These are real source-template gaps if the report is used to compare performance; they do not warrant UXI workflow changes. Keep the report explicitly descriptive and avoid treating throughput as user impact.

### 7. `scripts/tokens/token-diff-report.md`

**Evidence:** “Steps” 1–5 (lines 24–107) compare versions, classify additions/removals/renames/value changes, generate release/migration outputs, and propose codemods. The classification and output examples (68–154) label changes “breaking,” “migration-needed,” or “safe”; “Automation Notes” (156–162) blocks release without a migration guide.

**Decision:** No workflow addition. `docs/design-system-governance.md` already requires stable API/versioning and migration guidance for deprecation (lines 50–91), while UXI's design-system workflow requires consumer checks and migration path before deprecation and warns against auto-fixes. A token value change cannot be classified safe solely because it is additive or appears non-breaking; role, consumers, themes, platform, and rendered impact matter. Release blocking is governance policy, not a generic report rule.

**Clarity/precision:** The diff-to-impact-to-guide sequence is clear. “Impact” needs consumer/platform evidence and an explicit decision owner; generated classification/codemod should be treated as a proposal. UXI already covers these requirements. No genuine workflow gap.

### 8. `scripts/tokens/token-migration-helper.md`

**Evidence:** “Steps” 1–6 (lines 27–139) map old to new names/values, scan usages, preview, apply with backup, rescan, run tests/visual regression, then commit/push a PR. It allows manual or automatic maps and partial migrations (174–180); “Rollback” says `git checkout .` (181).

**Decision:** No workflow addition. UXI's design-system workflow and `docs/design-system-governance.md` already require migration paths, affected-consumer checks, validation, ownership, and explicit lifecycle decisions. This source is particularly actionable but should not be treated as a safe universal procedure: a textual scan can miss aliases/generated/runtime references, and a clean rescan is not proof of correct behavior. Its rollback instruction is overly broad because it can discard unrelated work; rollback should be scoped to the migration's reviewed changes. This is a real safety/precision issue in the source document, not missing UXI guidance.

**Clarity/precision:** Preview and post-migration checks are clearly separated, but there is no explicit consumer/platform matrix, mapping approval, protected-file boundary, or check of semantic equivalence for value changes. UXI already requires representative consumers and behavior checks. Do not import the broad rollback command; no new UXI workflow detail is needed.

## Overall disposition

No file warrants a new UXI workflow addition. The strongest source-side material is the staged diff/migration and release-note structure, which overlaps current governance and migration guidance. The principal weaknesses are blanket source-of-truth/blocking assumptions, metrics without definitions or attribution limits, and operational claims presented without task-specific evidence. No scripts were executed and no snapshot claims about tools, versions, APIs, thresholds, or integrations were verified. No UXI skill/reference files were changed; this review report is the only output.

## Reconciliation with current UXI

No changes were warranted. UXI already covers evidence-labeled reporting, validated component/token lifecycles, scoped migration and rollback planning, release notes, and measurement definitions/limitations. The source's rollback command and toolchain instructions are unsafe or environment-specific as written and were not imported or executed.
