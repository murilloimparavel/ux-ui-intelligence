# Knowledge graph baseline

Date: 2026-11-22
Scope: fourth evolution, local graph schema/retrieval/export for the Codex skill.
Repository state: existing first/second audit changes were present and uncommitted. No work was discarded.

## Baseline inventory

- One `SKILL.md`, index, six-domain taxonomy, component/foundation/decision/workflow references, source registry, local validator and 9 unit tests.
- `taxonomy.json` schema version 1 with 61 concepts: 9 foundations, 10 component families, 8 decision matrices, 4 workflows, 30 patterns.
- Concepts already have stable IDs, aliases, domains, direct canonical reference, source IDs, evidence class and definitions.
- Existing `related_ids`: 116 unique pairs, but they do not state relationship type, direction semantics, context, or evidence. They can be useful navigation hints but are not safe to interpret as typed graph claims.
- Canonical Markdown references are available to resolve concept owners. Source metadata exists in repository-level `SOURCES.md`, outside the installable skill directory.
- `SKILL.md` routes directly through `references/INDEX.md`; no graph search or visual export existed.
- `INDEX.md` had duplicate rows for searchable inputs and duplicated routes for navigation/feedback, obscuring retrieval choices.
- Existing QA before this pass: repository validator PASS, 9 tests PASS, Codex `quick_validate.py` PASS, `git diff --check` PASS.

## Risks and plan

1. Treating all `related_ids` as `RELATED_TO` would encode ambiguous relationships as meaningful facts. Keep them unchanged for migration compatibility and do not use them for graph expansion.
2. A query tool depending on repository-level `SOURCES.md` would fail after users install only the skill folder. Put compact source metadata required for graph nodes in the skill's canonical taxonomy; retain `SOURCES.md` as the human attribution document and validate IDs against it when the repository is present.
3. An unfiltered graph can overload context. Make search return a bounded path, a few references and explicit rationale; export only filtered views by default.
4. Build only relationships with explicit semantics and context. Make evidence-source links automatic from canonical `source_ids`; keep authored decision edges manually curated and source-linked where they make substantive claims.
5. Use a standard-library-only script inside the installable skill folder and preserve Markdown as the actual instructional source.
