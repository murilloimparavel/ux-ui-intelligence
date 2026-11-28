# Wave 36 brand squad review

## Scope and method

Reviewed exactly the eight requested files in the pinned snapshot `work/aiox-source/squads-filtered/brand-squad-sav/`. Compared them with the current UXI skill, especially `references/workflows/brand-to-interface.md`, `references/workflows/design-system.md`, `references/workflows/review-interface.md`, `references/foundations/visual-ui.md`, `references/foundations/visual-systems-and-engineering.md`, `references/foundations/evaluation-and-validation.md`, and `references/foundations/research-and-validation.md`. This is a document fit review only. Registry templates, agent roles, policies, schedules, process steps, and examples are source proposals, not product facts or validated methods. Nothing was executed.

## Per-file findings

### `data/registries/brand-violations-log.md`

- **Evidence:** Proposes a log with date, violation type, location, description, severity, status, and owner. Categories span visual, verbal, experiential, and legal issues. It defines severity as high when customer impact exists, medium for internal visibility, low for technical issues; requires notifying an owner with a correction deadline, verifying closure, and reviewing patterns monthly. It includes monthly/quarterly counts and resolution-time metrics, but no rubric, evidence/source field, affected user task/state, risk basis, priority rule, or definition of resolution time.
- **Decision:** No new generic violation registry or severity scale for UXI. For an interface review, adapt only the useful finding trace: actual UI location/state, observed evidence, user task/cost, owner where known, status, and retest result. UXI review/evaluation guidance already asks for located findings, method, evidence, impact, confidence, limits, and proportionate follow-up. A squad's notification deadlines and monthly cadence are organizational policy, not UXI defaults.
- **Comparison:** Source has a practical brand compliance log and categories beyond UXI, including trademark enforcement. UXI is more careful about treating a heuristic issue as a candidate risk rather than proof of harm and avoids generic severity definitions disconnected from the product's consequence.
- **UXI addition:** None. Existing review and validation references cover the interface-relevant subset.

### `data/registries/distinctive-assets-registry.md`

- **Evidence:** Uses a Sharp/Romaniuk fame-by-uniqueness grid to classify visual, sonic, and verbal assets into star, emerging, generic, or weak. Scores are blank; consumer category recognition and exclusive attribution are not operationally defined. It proposes quarterly consumer research and investment in emerging assets.
- **Decision:** Do not import the grid, categories, scores, or investment advice. UXI brand-to-interface already says distinctiveness and memorability claims need suitable research, not arbitrary scoring. In product UI, record approved asset source, intended use, owner, and relevant rendered size/theme/state only where they affect a concrete interface decision.
- **Comparison:** More brand-specific asset portfolio vocabulary, but less method detail and validation discipline than UXI's asset-to-token/component mapping and rendered-state checks. Sound assets and long-term consumer recognition are outside UXI unless the requested interface includes those modalities.
- **UXI addition:** None. Current asset source/usage and evidence guidance is sufficient.

### `data/registries/naming-registry.md`

- **Evidence:** Proposes a candidate-name database with date, name, client/project, score, status, and reason. Criteria include pronunciation in PT-BR and English, memorability, domain/handle/trademark availability, positive meaning, category differentiation, and market scalability. It requests availability checks, audience feedback when available, updates as projects progress, and INPI protocol numbers. The six dimensions have no weights, validation method, jurisdictional/legal protocol, source, or uncertainty field.
- **Decision:** Exclude as a UXI naming workflow. UXI explicitly does not promise trademark availability and does not require a Brand Engine/schema. If a product label is in scope, UXI can assess findability, comprehension, localization, and interface constraints based on actual user tasks and evidence; legal clearance and brand naming scores remain elsewhere.
- **Comparison:** Source is operationally more explicit about the candidate lifecycle, but its scores combine subjective and legal/digital checks without a defined method. UXI focuses on product language and task clarity and marks unknowns instead of implying a universal score.
- **UXI addition:** None. Do not add naming registry requirements to normal interface design.

### `docs/agent-roles-guide.md`

- **Evidence:** Defines five squad roles (Brand Strategist, Naming Specialist, Voice Architect, Visual Director, Research Analyst) with focus, activation triggers, deliverables, resources, and collaboration rules. It names a lead per project, requires squad resources/templates and quality gates, and assigns conflicts to the Brand Strategist.
- **Decision:** Exclude. It is an organizational staffing and escalation model, not an interface method. UXI provides task routing to focused references and expects named owners only where they matter to a design-system or brand handoff; it does not establish authority over a team's staffing.
- **Comparison:** More direct about role boundaries and conflict resolution. UXI is more scope-aware and avoids assuming these roles exist in the user's organization. The roles are examples from the source, not facts about the product or team under review.
- **UXI addition:** None. Existing handoff guidance already records responsible owner/consumers when needed.

### `docs/brand-governance-policy.md`

- **Evidence:** Proposes four approval tiers from automatic guideline use to Board approval for strategic decisions. It requires centralized/versioned assets, permission tiers, semiannual audits, partner guidelines and publication approval, contract clauses, and a six-step change process from written proposal through implementation and guideline update.
- **Decision:** Do not import its approval tiers, Board/C-level roles, partner contract requirements, or fixed audit cadence. UXI brand-to-interface already asks to identify the approved version and asset location, define who approves changes and how they reach design/code, communicate relevant updates, and track exceptions/status for broader efforts. Apply proportionally to the requested product context.
- **Comparison:** The source is more prescriptive about corporate governance, external partners, and escalation. UXI is deliberately lighter: it ties governance to affected product decisions and asks for owners, status, evidence, and downstream consumers without assuming a particular organization or approval hierarchy.
- **UXI addition:** None. No additional interface-specific control appears absent.

### `docs/brand-review-standards.md`

- **Evidence:** Checklist covers strategic alignment, logo/color/type/imagery and hierarchy, verbal tone and prohibited words, grammar, claims, factual accuracy, file formats/resolution, testing at sizes/devices, contrast and legibility. It assigns fixed review service levels of 1, 3, or 5 days and one, two, or three-plus reviewers by material category. Feedback should be specific, guideline-linked, prioritized, and solution-oriented.
- **Decision:** Adapt individual interface checks when relevant; do not adopt the checklist as a complete UXI review standard or inherit reviewer counts/deadlines. UXI explicitly reviews task hierarchy, states, accessibility, actual rendered combinations, keyboard/focus, responsive reflow, realistic content, and evidence. Brand consistency alone does not establish usable or accessible behavior. Its review-interface route already calls for findings tied to screen/state and user impact.
- **Comparison:** The source is more explicit on brand correctness and feedback etiquette, with a useful prompt to cite the guideline and separate blockers from minor requests. UXI has greater detail on behavior, state coverage, applicable accessibility criteria, and limits of source-only versus rendered review. The fixed turnaround/reviewer tiers lack workload/risk basis and are not transferable defaults.
- **UXI addition:** No broad addition. Potentially useful but already aligned: phrase feedback with a located observation, applicable guideline/evidence, user impact, priority, and actionable change. Existing UXI review guidance substantially covers this.

### `docs/changelog.md`

- **Evidence:** Gives a changelog entry format (date, change type, description, affected files, motivation), enumerates add/update/correction/removal/restructure categories, and records one dated Pack 4 entry with file counts and pt-BR language. It says significant changes must be recorded, minor typo/format edits may be omitted, entries should be newest first and concise.
- **Decision:** Do not add a standalone changelog requirement for UXI. For a maintained brand-to-interface system, UXI already recommends current approved version, meaningful changes, affected consumers, and the route to updates/questions. The listed pack counts and dated content are source metadata, not evidence about UXI or a product.
- **Comparison:** Source gives a clearer compact change-entry schema and ordering convention. UXI focuses on communicating meaningful changes and the impact on tokens, components, and consumers, rather than preserving every source-file edit.
- **UXI addition:** None. Existing version/change communication is enough; do not impose changelogs on narrow UI tasks.

### `docs/checklist-usage-guide.md`

- **Evidence:** Defines checklists as quality gates that complement judgment, organizes them by author/methodology, and instructs users to select by project phase, read first, mark items, document exceptions, justify all remaining items, and treat completion as approval to advance. Critical `!` items cannot be skipped. It encourages combining different authors' checklists, project customization, post-project review, and completion records.
- **Decision:** Do not import the “complete checklist equals approval” rule, multiple-author requirement, or mandatory phase gate. UXI reference index routes only relevant material, and its design-system family checklist is explicitly a relevance prompt rather than a completeness target. UXI evaluation distinguishes expert inspection from validation and requires scope-appropriate evidence and limits; unchecked items do not automatically establish failure, while checked items do not establish usability or conformance.
- **Comparison:** Source is more procedural about selecting and maintaining brand checklists. UXI is more careful about applicability, method fit, and what completion can prove. The two approaches align on checklists supporting, not replacing, judgment, but UXI rejects blanket completion as approval evidence.
- **UXI addition:** None. Existing guidance already gives stronger, task-specific checklist and evidence boundaries.

## Cross-file conclusion

These files add brand-squad operations: issue tracking, asset and naming registers, specialist staffing, approval tiers, review turnaround rules, squad changelog conventions, and checklist gates. Their detail is useful within that squad, but several universal-sounding rules have no supporting rationale or must not be mistaken for UXI defaults. The UXI brand-to-interface workflow already contains the product-relevant governance bridge: approved assets and version, sources and owners, semantic-role/component/state mapping, exceptions, affected consumers, actual interface review, and evidence-limited validation. No new UXI workflow addition is justified by these eight files. Reuse the specific review-feedback prompt only as an instance of existing located, evidence-linked findings, not as a new policy.
