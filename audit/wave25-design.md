# Wave 25 review: design registries and tokens

**Scope:** exactly the next eight assigned `design-squad-sav` files, in the given inventory order. All eight full file contents were read from the pinned snapshot under `work/aiox-source/squads-filtered/design-squad-sav/`. Review compares them with `skills/ux-ui-intelligence/SKILL.md`, `references/workflows/design-system.md`, `references/foundations/visual-systems-and-engineering.md`, and `references/foundations/evaluation-and-validation.md`.

**Recommendation:** no new design-system workflow rule is needed from these files. The workflow already states the useful principles more precisely: lifecycle evidence, contextual relevance, traceable provenance, uncertainty and limits, and claim-specific validation. The registries and token samples are useful as optional data-shape examples, but their sample entries are unverified content and their schemas should not become mandatory UXI artifacts or quality gates. No source, skill, inventory, or registry changes were made; this is a document-only assessment.

## File-by-file decisions

### 1. `data/registries/design-debt-registry.yaml`

- **Evidence:** Schema captures category, severity, user/team impact, effort, status, dates, owner. Sample debt records concern button radius inconsistency, inline validation and hard-coded dark-mode colors.
- **Decision:** No incorporation. At most, this is an optional example for recording a known system inconsistency and its impact/owner/status.
- **Existing-content comparison:** Design-system workflow §2 already asks for evidence-linked inventory, lifecycle status, decision, ownership, confidence and limits; §4 prioritizes by user cost, reuse, risk, reversibility and total cost. This is more complete than the registry's fixed severity/effort/date fields and discourages unsupported precision.
- **Limits:** Do not import the three sample issues, severity labels, effort estimates, dates, or named owners as facts. A debt ledger is not required for a focused request. If used, impact and estimates need provenance and uncertainty; status should follow the workflow's distinct lifecycle labels.

### 2. `data/registries/experiments-registry.yaml`

- **Evidence:** Schema records hypothesis, primary metric, variants, dates, sample size, winner, confidence and learnings. Entries assert 15%/20% hypotheses, 2,400/3,100 samples, 0.96/0.94 confidence, and measured lifts.
- **Decision:** No incorporation of a routine experiment registry or experiment-first process. Retain only the general idea that a selected evaluation should record its question, method, result and limitations.
- **Existing-content comparison:** SKILL.md §Work and output says not to default to A/B testing; use it when requested or when credible randomization/outcome evidence is needed and feasible. Evaluation-and-validation covers method selection, task-based checks and proportionate evidence. Design-system workflow §9 requires method, revision, environment, cases, results and limits, and labels claims narrowly.
- **Limits:** Snapshot numbers are example assertions, not verified research. Do not reuse them as benchmarks or promise a causal lift. Confidence without statistical method, denominator, allocation, stopping rule, population and uncertainty details is insufficient; experiment fields do not substitute for actual study evidence.

### 3. `data/registries/lessons-learned-registry.yaml`

- **Evidence:** Schema stores category, context, impact, action and status. Examples claim 40% infeasible components, two-week delay, 30+ support tickets, and accessibility regressions.
- **Decision:** No new workflow detail. A retrospective record linking context to a follow-up action can be a locally useful format when a real project calls for it.
- **Existing-content comparison:** Design-system workflow §7 already proposes a decision log/changelog with date/revision, evidence, trade-offs, owner, status and review trigger; §8 provides migration and governance guidance. Evaluation-and-validation requires exact scope and limits for claims.
- **Limits:** Do not treat sample anecdotes, rates, effects, or universalized lessons as evidence about the user's product. Do not make migration guides, CI gates, tech-lead review, or retrospectives mandatory for every system task. Scope follow-up to an observed event and its actual risk.

### 4. `data/registries/patterns-registry.yaml`

- **Evidence:** Schema records pattern name/category, status (`documented`, `validated`, `deprecated`), contexts, components, URL and last validation date. Examples label inline validation and empty-state CTA “validated.”
- **Decision:** No incorporation as a required catalog. The concepts of context, component dependencies, lifecycle and validation date can be optional local metadata where a catalog already exists.
- **Existing-content comparison:** The workflow explicitly says a design system is not a requirement to catalogue every pattern; §2 defines richer lifecycle labels (`Observed`, `Proposed`, `Implemented`, `Validated`, `Deprecated`) and requires evidence, method, revision and limits. §6 specifies usage context and contract.
- **Limits:** A date or `validated` enum alone does not substantiate validation. The broad contexts in the examples (e.g. “any list”) are not universal guidance. Do not canonize sample patterns, component IDs, paths, or states as product conventions.

### 5. `data/registries/research-insights-registry.yaml`

- **Evidence:** Schema includes study type, finding, evidence, impact, status, related feature and recommendations. Examples assert 7/10 usability participants, task completion/time, survey NPS and 42% detractors.
- **Decision:** No new rule. Its evidence-to-finding-to-recommendation linkage is already covered more carefully by UXI's observation/interpretation/proposal separation and research routes.
- **Existing-content comparison:** SKILL.md shared decision rules explicitly separate observation, interpretation and proposal, prohibit invented research, and mark assumptions/unknowns. Evaluation-and-validation insists that conclusions remain tied to methods, participant/task context and limitations.
- **Limits:** Treat all sample findings and metrics as unverified fixture content. Do not generalize small samples, correlation, or recommendation lists to a whole population, infer causal impact, or call a recommendation validated. Preserve date, population, task, method and limitations when recording actual research.

### 6. `data/registries/tokens-registry.yaml`

- **Evidence:** Schema records token ID, global/alias/component layer, category, light/dark values, active/deprecated state, replacement and usage count. Examples include semantic aliases, spacing, button background, elevation, and counts.
- **Decision:** No new rule. The optional layering vocabulary is consistent with existing foundations; do not import the schema or counts as mandatory.
- **Existing-content comparison:** Design-system workflow §5 already recommends distinguishing primitives, semantic roles and component decisions only where useful, with meaning, source/value, theme/platform, consumers, lifecycle, constraints and migration. It warns against one-off tokenization and requires checking actual states. Visual-systems foundation similarly advises stable semantic roles, understandable aliases and actual-state contrast checks.
- **Limits:** Counts in a registry are not verified usage scans, and zero counts do not establish absence. Sample values and themes are not product truth. Resolve missing/circular aliases by tracing consumers and meaning; don't select arbitrary fallbacks. Do not prescribe three layers or an exchange format universally.

### 7. `data/tokens/alias.tokens.json`

- **Evidence:** Full JSON contains color aliases for surfaces/text/actions/feedback/borders, typography roles and elevation values, with descriptions on some values. It includes literal white and translucent overlay values as well as references to global tokens.
- **Decision:** No token names, values, or schema to incorporate. A semantic-role example may be useful only as an illustration, with the existing workflow's conditional framing.
- **Existing-content comparison:** Workflow §5 already names text, surface, border, focus and status as examples, asks for source, theme/platform scope, consumers, lifecycle and constraints, and says to verify rendered colors in relevant states. That is more precise than this static example and avoids imposing its taxonomy.
- **Limits:** The snapshot does not establish these aliases, references, contrast results, dark-theme mappings, or descriptions as correct or shipped. Literal values may be intentional but need context and theme support. A token value alone cannot establish visible contrast where compositing or states matter (evaluation-and-validation, accessibility check scope). No JSON/schema validation or consumer tracing is claimed.

### 8. `data/tokens/component.tokens.json`

- **Evidence:** Full JSON provides component-specific references for button variants, input, card, modal, toast and badge, covering some visual properties and states such as hover, focus, error, disabled and feedback severity.
- **Decision:** No new workflow detail. Component-level token examples can illustrate one implementation approach only if directly relevant to an existing system.
- **Existing-content comparison:** Workflow §5 already says component-specific decisions may be useful but are not required; §6 asks for purpose, semantic contract, behavior, ownership and meaningful reachable states. It also says compare tokens to actual implementation and rendered states, without assuming names/static values prove fidelity. Evaluation-and-validation explains checks needed for actual behavior and accessibility.
- **Limits:** JSON entries do not prove the components exist, that the token references resolve, that the listed states are complete, or that any token is appropriate. Do not treat the sample as a full component contract or accessibility validation. No rollout, parity or implementation work is implied.

## Document-only boundary

This review only assesses possible guidance for the UXI design-system workflow. It does not modify the skill, references, source snapshot, inventory, registries, token files, product code, or any external system. It does not validate the sample data, resolve token references, inspect actual consumers, or establish that the sample studies, impact estimates, owners, dates, component behavior, or token values are real. The sole output is this review document.
