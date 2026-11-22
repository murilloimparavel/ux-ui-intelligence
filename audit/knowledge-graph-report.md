# Knowledge graph evolution report

Date: 2026-11-22. Scope: Fourth Evolution in the Codex UX/UI skill. No push, release, global installation, or deployment performed.

## Architecture and migration

- Preserved the 61 schema-v1 taxonomy concept IDs in `tests/fixtures/taxonomy-v1-concept-ids.json`; upgraded the taxonomy metadata to schema 2 and graph schema 1 without deleting concepts or changing their legacy `related_ids`.
- Kept `references/taxonomy.json` as the single authored graph/catalog source. Typed edges and compact support nodes are authored there. Canonical Markdown remains the instructional source; generated graph JSON and Mermaid are disposable, checked artifacts.
- Added 10 explicit support nodes for user intents, problems, a contraindication condition, and interface states. Existing concepts remain the 61 stable IDs.
- Added typed edges and iteratively removed broad associations during retrieval evaluation. Final authored edge count is reported by `knowledge_graph.py analyze`. Source and document edges are derived from `source_ids` and `canonical_ref`, never separately maintained.
- Added an in-skill source catalog mirroring the 27 source IDs already registered in `SOURCES.md`, so the installed skill does not depend on repository files outside its bundle. The validator verifies catalog/source ID parity.
- Legacy `related_ids` are not interpreted as `RELATED_TO`; they lack direction, semantics, context, and evidence. This prevents ambiguous relationships from contaminating graph retrieval.

## Relation model

The versioned registry defines `APPLIES_TO`, `SOLVES`, `REQUIRES`, `AVOID_WHEN`, symmetric `ALTERNATIVE_TO`, symmetric `CONFLICTS_WITH`, generated `SUPPORTED_BY`, `VALIDATED_BY`, `HAS_STATE`, deliberately low-weight `RELATED_TO`, `SUPPORTS_INTENT`, and generated `DOCUMENTED_IN`. Authored relations carry context and registered source IDs. Generated evidence/document links inherit existing canonical metadata.

## Local retrieval and visualization

The installable `scripts/knowledge_graph.py` uses only Python's standard library. It supports lexical query, exact concept ID, domain, concept type, component family, intent, relation constraints, depth 0-3, result/reference caps, JSON/Markdown, graph analysis, Mermaid, and DOT. Scores are documented as deterministic heuristics, not confidence probabilities. Paths record both stored edge direction and traversal direction; cycles are guarded by path membership. Default output is bounded and references point to Markdown instructions.

Examples:

```sh
python3 scripts/knowledge_graph.py search --query "stale search results" --depth 2 --max-docs 4
python3 scripts/knowledge_graph.py search --intent UXI-INTENT-TRIAGE --relation SUPPORTS_INTENT --depth 1 --format json
python3 scripts/knowledge_graph.py visualize --domain interaction-components --relation AVOID_WHEN --depth 1 --format mermaid
python3 scripts/knowledge_graph.py analyze
```

`SKILL.md` and `references/INDEX.md` route complex multi-component tasks through graph retrieval while retaining direct Markdown fallback and progressive loading.

## Retrieval evaluation

Ten authored scenarios cover triage/undo, stale live search, form recovery, table/grid choice, dashboard interpretation, menus/command palette, permissions, reduced motion, a team-invitation journey, and click-count versus destructive-action safety. Expected concepts/references and unsafe/irrelevant classes are documented in `evals/graph-retrieval.json`. The local search process was executed once per scenario; exact per-case results and metrics are in `evals/graph-retrieval-results.json`.

Observed on this curated set: macro concept precision **0.813**, recall **0.967**, and mean extra references **0.2**. These are descriptive values for authored expected sets. The direct `INDEX.md` comparison is a documented human routing baseline, not a separately executed search engine or model behavior. Therefore, no statistically or behaviorally validated improvement is claimed. The curated set still reveals edge cases: one data-grid query misses one of three expected concepts; broad inbox/search queries include additional concepts that may be useful, but are not part of the minimum expected set.

Cost/context controls: max 20 concepts, max 8 documents, default 10 concepts/4 documents, depth capped at 3, and each recommendation includes approximate Markdown word count. Runtime was only standard-library Python and 10 subprocess invocations; exact elapsed time is not used as a performance claim.

## QA and validation

- Structural schema checks: unique IDs, retained v1 IDs, six domains, owner/index resolution, source catalog parity, valid types/relations/endpoints, unique edges, source/context requirements, and canonical references.
- Generated-artifact freshness check runs through the repository validator.
- Retrieval unit tests cover determinism, an explicit problem query and explanatory relation path, intent lookup, result/reference caps, no-match behavior, and validator rejection of a context-free edge.
- Portable runtime was exercised directly through the skill-directory script; no repository-only source dependency is used.
- Codex behavior: no fresh multi-prompt Codex evaluation was run for this fourth evolution. Existing `evals/codex-forward-evaluation.md` is preserved and explicitly self-scored in-session evidence for the earlier evolution, not evidence of graph retrieval behavior.

## Gaps and limitations

- Ten support nodes and a small authored edge set do not yet comprehensively model all 61 concepts. Many cross-domain relations are deliberately absent rather than inferred from ambiguous `related_ids`.
- Lexical scoring is simple and language-dependent. Queries in Portuguese/English need richer curated aliases and evaluated examples; token overlap does not understand intent semantically.
- A curated, author-written test set can overfit aliases and expected routes. Independent evaluators, repeated clean-session Codex runs, and actual task outcomes are still needed.
- Current visualization filters are bounded and deterministic, but overview Mermaid is a snapshot; use filtered `visualize` for task-specific views.
- Source catalog fields are concise attribution metadata and inherit the review date from the established registry; this does not replace reading the sources or imply new source review in this evolution.
- No new external web research was needed to implement the graph layer. Existing references and source reviews remain attributed in `SOURCES.md`.
