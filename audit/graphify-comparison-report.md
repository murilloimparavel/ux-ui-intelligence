# Sixth evolution: Graphify-inspired knowledge graph engineering

Date: 2026-11-22. Scope: deepen and evaluate the Codex-compatible `ux-ui-intelligence` graph retrieval layer. Repository research used authenticated `gh api` against the public Graphify repository at pinned commit [`3671f31124fdb1de4ec4e485b1bcd7059726a5f3`](https://github.com/Graphify-Labs/graphify/tree/3671f31124fdb1de4ec4e485b1bcd7059726a5f3). No clone, copied upstream implementation, dependency installation, commit, or push was performed in this continuation.

## Executive summary

The existing authored taxonomy remains the source of truth. This evolution improved retrieval correctness and observability rather than replacing the graph architecture: fixed a result-collection indentation defect; made Portuguese/English query normalization more predictable; surfaced exact alias collisions; clarified typed-edge traversal and provenance; added safe, bounded, replayable section reads; expanded health diagnostics; and introduced repeatable same-set and edge-case retrieval evaluations.

The 12 new deterministic operation scenarios pass. On the previous ten-query set, the current implementation retrieves all expected concepts within the top five, compared with the prior aggregate recall of 0.967. However, macro precision under the old narrow expected-set rubric falls from 0.813 to 0.507, and mean extra recommended references rise from 0.2 to 0.9. This is a measurable regression against that rubric, not evidence of degraded UX recommendations: the new graph surfaces additional plausible concepts and references that the original minimum-route rubric did not label relevant. The rubric needs independent review before an improvement claim is possible.

No actual Codex fresh-session behavior evaluation was run. The executed tests call the bundled Python graph operations directly. They establish deterministic tool behavior for these cases only, not that Codex will autonomously choose the graph tool or produce better product designs.

## Graphify practices reviewed

The comparisons below use source files at the pinned upstream revision. The skill adapts design principles; it does not copy Graphify code or adopt its general-purpose codebase extraction pipeline.

| Graphify practice | Evidence | Decision for this skill |
| --- | --- | --- |
| Resolve Markdown sections from headings at read time, enforce root containment, cap output, and warn when a requested heading cannot be found | [`sections.py`](https://github.com/Graphify-Labs/graphify/blob/3671f31124fdb1de4ec4e485b1bcd7059726a5f3/graphify/sections.py) | Adapted. The tool parses current Markdown headings, respects frontmatter and fenced code, constrains reads to the reference root, rejects oversized files, caps section text, reports line locations, and accepts a returned section ID or exact `--heading`. Line numbers are recalculated rather than treated as stable identifiers. |
| Refuse ambiguous endpoint resolution and make path direction explicit and deterministic | [`paths.py`](https://github.com/Graphify-Labs/graphify/blob/3671f31124fdb1de4ec4e485b1bcd7059726a5f3/graphify/paths.py) | Adapted to the local relation registry. Directed relations remain directed; explicitly symmetric relation types can be traversed in reverse, with stored endpoints and `against_direction` included in each result. Alias ambiguity returns candidate IDs instead of choosing one by iteration order. |
| Explain graph health with hubs, cycles, surprises, gaps, and actionable questions | [`analyze.py`](https://github.com/Graphify-Labs/graphify/blob/3671f31124fdb1de4ec4e485b1bcd7059726a5f3/graphify/analyze.py) | Adapted selectively. Diagnostics now distinguish isolated content from content without authored typed links, report ambiguous aliases, provenance/reference issues, limited evidence, missing alternatives or contraindications, and stale generated output. A missing edge is labeled a documentation gap, never proof of safety. Broader cycle/surprise mining is deferred because the current authored graph is intentionally small. |
| Treat untrusted labels/paths as data and constrain filesystem access | [`security.py`](https://github.com/Graphify-Labs/graphify/blob/3671f31124fdb1de4ec4e485b1bcd7059726a5f3/graphify/security.py) | Adapted for the local Markdown reader through resolved-path containment and a 2 MB reference-file limit. This skill does not parse user-supplied source trees or execute graph labels. |
| Validate cache freshness against source material and transformations | [`cache.py`](https://github.com/Graphify-Labs/graphify/blob/3671f31124fdb1de4ec4e485b1bcd7059726a5f3/graphify/cache.py) | Not adopted. A small static authored JSON taxonomy and two deterministic generated files do not justify a cache subsystem; `build --check` directly regenerates expected contents and compares them. |
| Separate parsing, extraction, clustering, embeddings, and multi-format graph construction | [`ARCHITECTURE.md`](https://github.com/Graphify-Labs/graphify/blob/3671f31124fdb1de4ec4e485b1bcd7059726a5f3/ARCHITECTURE.md) | Not adopted. This is a curated UX knowledge catalog, not an arbitrary-code ingestion product. Automated extraction, embeddings, clustering, and additional dependencies would increase ambiguity and maintenance without current evidence of need. |
| Test deterministic ordering, section edge cases, path confidence, security, and benchmark behavior | [upstream tests](https://github.com/Graphify-Labs/graphify/tree/3671f31124fdb1de4ec4e485b1bcd7059726a5f3/tests) | Adapted as local regression cases for determinism, section identity, ambiguity, safe no-match behavior, relation direction, diagnostic gaps, and retrieval contracts. The benchmark explicitly separates executable operations from authored expectations. |

Additional inspected upstream files: [`test_markdown_sections.py`](https://github.com/Graphify-Labs/graphify/blob/3671f31124fdb1de4ec4e485b1bcd7059726a5f3/tests/test_markdown_sections.py), [`test_path_cli.py`](https://github.com/Graphify-Labs/graphify/blob/3671f31124fdb1de4ec4e485b1bcd7059726a5f3/tests/test_path_cli.py), [`test_security.py`](https://github.com/Graphify-Labs/graphify/blob/3671f31124fdb1de4ec4e485b1bcd7059726a5f3/tests/test_security.py), and [`BENCHMARKS.md`](https://github.com/Graphify-Labs/graphify/blob/3671f31124fdb1de4ec4e485b1bcd7059726a5f3/BENCHMARKS.md). Upstream tests and benchmark values were treated as design references, not as evidence for this skill.

## Changes and rationale

### Retrieval and explainability

- Fixed `search()` result assembly so every ranked candidate is appended. A regression test verifies more than one result is returned.
- Normalized Unicode accents and common Portuguese/English stopwords; removed permissive partial substring matching that made generic tokens look like strong matches. Added practical aliases for Portuguese queries and invitation/role-management journeys.
- Exact shared aliases are now reported as ambiguous candidate sets. `triage` intentionally returns both inbox and intent candidates rather than silently selecting one.
- Contraindication retrieval requires a strong lexical seed at one end of the authored `AVOID_WHEN` relation. This reduces unrelated safety warnings caused by graph expansion while retaining the destructive-action warning in relevant queries.
- Path output preserves relation context, source IDs, review/origin status, stored endpoints, traversal endpoints, and reverse traversal for registry-declared symmetric relations.
- Search and path results expose bounded canonical references and provenance. Ranking remains a deterministic lexical heuristic, never a probability or UX-quality score.

### Bounded section retrieval and safety

- Heading discovery skips YAML frontmatter and fenced code blocks, including tilde fences and longer closing fences.
- Reference resolution is constrained beneath the skill's `references/` directory; only Markdown files are accepted; files above 2 MB are refused.
- A section can be read using a concept and optional `--heading`. Output includes a `SEC:<canonical-reference>#<normalized-heading>` identifier, current line range, and truncation status. Passing the section identifier repeats the read after recalculating the heading location.
- A missing or moved heading returns an explicit result and available headings rather than silently selecting another section.

### Graph diagnostics

`analyze` now separates nodes with no graph edges from nodes with document/source edges but no authored semantic edge. `diagnose` reports alias ambiguity, edge provenance defects, missing sources/references, high-degree nodes, limited evidence classes, generated-file staleness, and gaps for absent `ALTERNATIVE_TO` / `AVOID_WHEN` documentation.

Current graph snapshot: 129 nodes, 221 total edges, 12 authored typed edges, and 209 derived source/document edges. No content nodes are completely isolated; 53 content nodes have no authored typed edge. This is an intentional boundary of curated coverage, not a reason to infer relationships from legacy `related_ids` (116 such legacy associations remain excluded from typed traversal). The graph contains one authored `AVOID_WHEN` edge, two `SOLVES` edges, and nine `SUPPORTS_INTENT` edges. There are 12 detected exact alias collisions, including intentional pairs such as `triage` and `permissions`; ambiguous lookup is surfaced to the caller. The health tool identifies 30 concepts without a curated alternative edge, 29 without a contraindication edge, and three nodes whose linked evidence is limited to examples, format documentation, or implementation repositories. These counts are catalog-coverage signals, not safety or evidence-quality verdicts.

## Evaluation protocol and observed results

Evaluation files:

- [New scenarios](../evals/graphify-evolution.json): 12 cases including Portuguese queries, ambiguous aliases, intentional no-match, directed positive/negative paths, bounded section lookup, motion/search feedback, permission journeys, and destructive-action constraints.
- [Evaluation runner](../scripts/evaluate_graph_retrieval.py): standard-library-only, loads the bundled graph, repeats read operations to check deterministic output, records timing and result traces, and re-runs the previous ten query strings against the current implementation.
- [Executed results](../evals/graphify-evolution-results.json): operation results, metrics, per-case current-vs-prior values, runtime, and the historical snapshot.
- [Saved previous result snapshot](../evals/graphify-evolution-baseline.json): exact per-case baseline from the published implementation before this evolution.

Latest executed results for the 12 new operation cases: all contracts pass; macro precision@5 **0.825**; micro recall@5 **0.889**; contraindication recall **1.0** for cases expecting one; ambiguous-candidate recall **1.0**; mean extra references **0.0**; all 12 cases deterministic. Search median latency is measured in-process and excludes interpreter and graph-load startup; it is not a production performance claim.

Same ten historical queries, evaluated with the same authored expected sets and top-five cutoff:

| Measure | Prior executed snapshot | Current execution |
| --- | ---: | ---: |
| Macro precision@5 | 0.813 | 0.507 |
| Macro recall@5 | 0.967 | 1.000 |
| Mean extra references | 0.2 | 0.9 |
| All expected-set contracts | 9/10 | 10/10 |

The new tool retrieves more relevant candidates and references because the expanded taxonomy contains more component, state, and decision nodes. The previous expected sets mostly identify minimum routes, not every relevant candidate, so precision and “extra reference” scores penalize plausible related context. Still, the scores are strictly worse under that authored rubric and should remain visible. There is no blinded external relevance judgment, user outcome data, or independent benchmark. Review the candidate-level traces in the JSON before tuning for fewer results; blindly optimizing to the narrow target set could hide useful states or alternatives.

### Executed tests versus documented behavioral scenarios

- **Executed:** Python graph operations for the 12 new scenarios; same ten older query strings; deterministic repeat for read/search/path/section operations; local unit and structural validators listed in QA below.
- **Documented but not executed as Codex behavior:** `evals/codex-forward-evaluation.md` and the prompt scenarios in `evals/activation-and-quality.md` are instructions for fresh-session skill activation/recommendation review. This evolution did not launch separate Codex sessions, blind-score full journeys, inspect a live customer app, or conduct user research.
- **Not measured:** recommendation correctness on real design tasks, accessibility conformance of any shipped interface, task completion, time-on-task, production retrieval cost, or quality lift attributable to Codex following this skill.

## Taxonomy integrity and architecture

- Existing 61 concept IDs and legacy fields remain intact; the existing graph/source-of-truth split remains unchanged.
- Typed edges retain explicit direction, relation type, context, source IDs, origin, editorial status, and review metadata. `related_ids` are still excluded from graph traversal because their semantics and evidence are not typed.
- Generated JSON and Mermaid remain deterministic derived artifacts; `build --check` is the freshness gate. No embedding, network retrieval, index database, or new package was introduced.
- The installed skill bundle remains portable and Python standard-library-only. README, SKILL routing, and the reference index now document heading-qualified section reads and the interpretation of diagnostic gaps.
- The main trade-off is intentionally incomplete semantic connectivity. Adding many inferred relations would increase coverage numbers but reduce traceability. Expand authored relations only when a specific task, source, and direction can be justified.

## QA results

The prior suite is retained and expanded. Graph evaluation cases call the local operations; they are not described as Codex behavior tests.

| Check | Observed result |
| --- | --- |
| `knowledge_graph.py build` | Passed; generated JSON and Mermaid snapshot refreshed. |
| `scripts/evaluate_graph_retrieval.py` | Passed: all 12 new operation contracts and all ten historical expected-set contracts. Metrics and case traces are saved in `evals/graphify-evolution-results.json`. |
| `scripts/validate_skill.py` | Passed: structure, routes, taxonomy, sources, frontmatter. |
| `python3 -m unittest discover -s tests -v` | Passed: 22 tests. |
| Codex `skill-creator` `quick_validate.py` | Passed: “Skill is valid!” |
| `knowledge_graph.py build --check` | Passed: generated artifacts current. |
| CLI smoke checks | `explain`, directional `path`, bounded `section --heading`, `diagnose`, and DOT `visualize` all exited successfully. Section returned `SEC:components/collections-and-data-grids.md#data-grid-behavior` at current lines 9–22. |
| `git diff --check` | Passed. |
| Changed-file scan for local absolute paths and common token/key patterns | No matches. |

The Codex fresh-session behavior suite and real user testing remain unexecuted; see the limitations above.

## Remaining gaps

1. Author independent relevance judgments or have a second reviewer classify retrieved candidates and references before interpreting precision changes.
2. Expand typed graph coverage only where the relation semantics and source are explicit; current authored links cover a small subset of 71 content nodes.
3. Run fresh-session Codex behavioral checks for ambiguous task scope, competing constraints, long journeys, no-evidence questions, tool-use decisions, and refusal to add unnecessary elements/steps/motion.
4. Broaden multilingual aliases with evaluation cases written independently of implementation changes to reduce overfitting.
5. Add platform-specific keyboard/screen-reader interaction checks only if the skill begins shipping interactive tooling; the current artifact is a static knowledge skill.
