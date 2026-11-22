# Gap analysis and migration map

Date: 2026-11-22. Severity reflects risk to retrieval or decision quality, not measured user harm.

## Gap register

| ID | Target module | Severity | Evidence in baseline | Correction | Acceptance |
| --- | --- | --- | --- | --- | --- |
| GAP-01 | Router and reference index | P1 | Eight broad routes and no component/decision lookup. | Add `references/INDEX.md` with direct routes by goal and pattern; keep SKILL.md concise. | Every in-scope reference has an index route; prompt cases name expected references. |
| GAP-02 | Taxonomy and ownership | P1 | No stable concept IDs or canonical owner map. | Add taxonomy, stable `UXI-*` IDs, type, aliases, owner, relations, status, review date. | IDs unique; relations resolve; owner files exist. |
| GAP-03 | Component catalog | P1 | Several requested families have no actionable guidance. | Add focused references for search/filtering, inbox, navigation/overlays, collections/data grids, charts/dashboards, forms/settings/permissions, collaboration/states. | At least one complete, scoped exemplar per family with states, tradeoffs, accessibility and validation. |
| GAP-04 | Decision support | P1 | Table/card discussion exists, but no consistent choice matrices. | Add matrices for cards/table, overlay/page, search/browse, pagination/infinite scroll, autosave/save/undo, motion/no motion, chart choice. | Each matrix has context, selection signals, tradeoffs, exceptions, validation. |
| GAP-05 | Workflows | P2 | Review process is brief; no reusable end-to-end checklists for design/audit. | Add small workflows for UI review, flow design, component review, validation/reporting. | Workflow states input, sequence, evidence, output, and stop/unknown rules. |
| GAP-06 | Evidence and sources | P1 | Bibliography has few dates, scopes, limitations, and source-level confidence. | Add stable source IDs and evidence classes; refresh official sources and record access/review date. | Every catalog claim points to sources or is labeled synthesis; no unsupported population claims. |
| GAP-07 | Evaluation coverage | P2 | 9 positive and 4 negative cases leave decision/component edge cases untested. | Add 15 requested behavioral scenarios with expected route and observable quality criteria. | Cases cover all named decisions, safety/accessibility, uncertainty, and routing boundaries. |
| GAP-08 | Validation | P1 | No tests for broken routes, duplicate IDs, unresolved relations/source IDs, or orphan references. | Extend standard-library validator and add controlled invalid-bundle tests. | Valid bundle passes; each invariant has a failing fixture or unit case. |
| GAP-09 | UX fundamentals breadth | P2 | Mental models and heuristics appear, but IA/interaction/UI engineering and human factors are fragmented. | Consolidate ownership into six foundation modules without duplicating component recipes. | All six foundations have clear scope and routes; material is preserved or explicitly retired as redundant. |

## Section-by-section migration map

| Existing file / section | Destination | Action |
| --- | --- | --- |
| `SKILL.md` all sections | `SKILL.md` and `references/INDEX.md` | Keep global safety, evidence rules, scope, and output scale in entrypoint. Move route lookup into index and retain concise route cues. |
| Human factors: Frame the task; Cognitive principles as questions | `foundations/human-behavior-and-cognition.md` | Preserve and enrich with limits on generalizing findings and inclusive context. |
| Human factors: Choose proportionate methods; Plan validation | `foundations/research-and-validation.md`, workflow `validate-and-report.md` | Preserve method selection and limitations; link operational sequence from workflow. |
| Journeys: Choose the right model; Organize for findability | `foundations/journeys-and-information-architecture.md` | Preserve definitions and findability; add cross-links to navigation/search families. |
| Journeys: Search, filters, and sorting; Search at scale | `components/search-and-filtering.md` | Preserve all existing scaling/race-condition guidance; add facets, applied-filter state, empty recovery, URL/state, keyboard, responsive behavior. |
| Journeys: Cover states | `foundations/interaction-and-states.md` and component-specific state sections | Preserve universal state taxonomy; refer to it from specialized patterns. |
| Interaction: Specify the interaction; Feedback and status | `foundations/interaction-and-states.md` | Preserve action/feedback/error/recovery requirements. |
| Interaction: Interaction quality pass | `workflows/review-interface.md` | Preserve as an operational checklist and link motion/accessibility references. |
| Design systems: System boundaries; Governance and adoption; Audit questions | `foundations/visual-systems-and-engineering.md` | Preserve system governance and add implementation constraints. |
| Visual UI: Establish hierarchy; Responsive review | `foundations/visual-systems-and-engineering.md` | Preserve hierarchy, realistic content, responsive and zoom requirements. |
| Visual UI: Choose patterns in context | `decisions/cards-vs-table.md`, `components/collections-and-data-grids.md` | Preserve tradeoffs and expand decision criteria and behavior details. |
| Motion design all sections | `foundations/motion-design.md`, `decisions/motion-or-stillness.md` | Preserve purpose, reduced motion, performance, interruptibility; matrix owns choice criteria. |
| Evaluation: Review protocol; Finding format; Validation options | `workflows/review-interface.md`, `workflows/validate-and-report.md` | Preserve evidence/confidence and finding template; separate inspection from validation. |
| Collaboration and handoffs all sections | `foundations/collaboration-and-handoffs.md`, component family pages, `workflows/design-a-flow.md` | Preserve handoff and delegation guidance; add pattern-specific conflict/ownership notes. |
| `SOURCES.md` all sections | `SOURCES.md` and catalog metadata | Keep human-readable source inventory, assign stable IDs and add scope/limitations/review date. |
| Existing activation/evaluation cases | `evals/activation-and-quality.md` | Preserve existing prompts; expand decision/component cases and negative routing. |
| Validator/tests | Same locations | Expand to nested references and machine-checkable invariants; do not add runtime dependencies. |

## Research scope and limits

Primary sources checked during this run:

- Agent Skills Specification, `https://agentskills.io/specification`, retrieved 2026-11-22. It defines a directory with required `SKILL.md`, optional references, relative links, and progressive disclosure; the skill body is unconstrained Markdown. Scope: packaging format, not UX content quality.
- OpenAI, “Build skills”, `https://developers.openai.com/plugins/build/skills`, retrieved 2026-11-22. It recommends focused user goals, concise instructions, supporting references, clear workflow boundaries, and representative activation/output evals. Scope: OpenAI plugin skill authoring; not a general HCI standard.

Other topic sources in `SOURCES.md` remain candidate references and have not all been re-reviewed during this pass. In particular, paid/limited standards (ISO), books, and vendor guidance cannot be treated as equivalent to open primary empirical research. The resulting material is a practice synthesis, not a systematic literature review or proof of effectiveness.
