# Baseline audit

Date: 2026-11-22
Repository: `murilloimparavel/ux-ui-intelligence`
Commit reviewed: `009eac8` (`Create cross-agent UX/UI intelligence skill`)
Branch: `main`, tracking `origin/main`. Working tree was clean before this audit.

## Baseline QA

- `python3 scripts/validate_skill.py`: PASS (structure, links, frontmatter).
- `python3 -m unittest discover -s tests -v`: PASS, 4 tests.
- Existing tests cover routed-file existence, positive/negative activation examples, and some large server-side search guidance. They do not yet prove index completeness, stable IDs, catalog schema, or robust negative validator cases.

## Inventory and section map

| Existing file | Existing sections | Current role / observed coverage |
| --- | --- | --- |
| `skills/ux-ui-intelligence/SKILL.md` | Route the work; Shared decision rules; Work and output; Collaboration | Single entrypoint with eight direct routes, evidence discipline, scope, states, and handoffs. |
| `references/human-factors-and-research.md` | Frame the task; Choose proportionate methods; Cognitive principles as questions; Plan validation | Research framing, mental models, qualitative/quantitative method limits. |
| `references/journeys-and-information-architecture.md` | Choose the right model; Organize for findability; Search, filters, and sorting; Search at scale; Cover states | Flows/IA, advanced list search including server-side races and metrics, and state coverage. |
| `references/interaction-design.md` | Specify the interaction; Feedback and status; Interaction quality pass | Control behavior, feedback, validation, recovery, keyboard/touch. |
| `references/design-systems.md` | System boundaries; Governance and adoption; Audit questions | Reuse, system governance, adoption, component audit. |
| `references/visual-ui.md` | Establish hierarchy; Choose patterns in context; Responsive review | Visual hierarchy, table/card tradeoffs, responsive review. |
| `references/motion-design.md` | Decide whether motion helps; Shape the movement; Accessibility and performance; Review checklist | Purposeful motion, reduced motion, performance. |
| `references/evaluation-and-validation.md` | Review protocol; Finding format; Validation options | Expert review, evidence/confidence, validation choices. |
| `references/collaboration-and-handoffs.md` | Handoff content; Parallel reviews | Handoff structure and independent review guidance. |
| `SOURCES.md` | HCI/accessibility; UX/IA/interaction; visual/motion; skill format; license notes | Human-readable, mostly unstructured bibliography; some source freshness/license claims need dated evidence. |
| `evals/activation-and-quality.md` | Should activate; Should not activate; Output review questions | 9 positive and 4 negative examples, with one detailed scale-search case. |
| `scripts/validate_skill.py` | N/A | Standard-library link/frontmatter/fence/placeholder checker. Root is fixed; nested reference structure and taxonomy are not validated. |
| `tests/test_skill_bundle.py` | N/A | Four baseline structural/content smoke tests. |
| `README.md` | Portuguese; English; Install; QA; sources/license | Bilingual overview and installation guidance. |

## Dependencies and constraints

- Runtime/build dependencies: none found in the reviewed skill bundle; QA uses Python standard library.
- Local references use Markdown links. No broken links found by baseline validator.
- No dedicated taxonomy, source IDs, decision matrices, component catalog, or reference index exists.
- No duplicate whole modules found. Some content ownership overlaps between interaction, motion, visual, and evaluation modules and should be clarified by routing/index links rather than copying.
- No obvious contradictory behavior rules found. The entrypoint limits unauthorized side effects; detailed review guidance maintains evidence/assumption boundaries.
- Search at scale is materially more detailed than other component guidance, creating uneven coverage.

## Risk register

| Priority | Risk | Evidence |
| --- | --- | --- |
| P1 | Retrieval can route to broad discipline modules but not to component-specific patterns or explicit decision aids. | Only eight flat references; no index, component catalog, or decision matrices. |
| P1 | QA can miss dead-end/orphan references and duplicate or broken conceptual identifiers because there is no index or taxonomy. | Validator checks links and existence but no route completeness, IDs, or orphans. |
| P1 | Claims about current upstream licenses and source currency are not time-stamped or tied to named review evidence. | `SOURCES.md` says “At the time of review” without a review date or scope per source. |
| P2 | Component coverage is uneven: search is deep while inbox, charts, data grids, forms, navigation, and collaboration patterns are only incidental or absent. | Existing modules contain no family-level catalogue entries. |
| P2 | Evaluation cases are too few to exercise the range of behaviors requested for a professional UX/UI skill. | 9 positive, 4 negative cases; no defined set of component/decision edge cases. |
| P2 | Existing unit tests rely partly on wording and do not test failure behavior of the validator. | Search terms are asserted as literal strings; no corrupted-bundle tests. |

## Planned correction

1. Establish an explicit, shallow reference index and taxonomy with stable IDs and ownership.
2. Preserve current material while reorganizing into six foundations, component-family references, decision matrices, and short operational workflows only where useful.
3. Add a source registry with stable source IDs, source type, scope/limitations, review date, and confidence notes; distinguish normative standards, primary research, guidance, and examples.
4. Expand eval prompts and make validator/tests verify structure, routes, IDs, source references, and negative cases.
5. Keep installation and usage instructions intact, and do not publish, push, install globally, or add dependencies in this run.
