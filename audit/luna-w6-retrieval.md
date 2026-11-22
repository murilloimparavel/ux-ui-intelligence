## Wave 6 independent review

**Overall: PARTIAL.** The current skill files support bounded, read-only graph search and preserve the safety relation, but retrieval has reproducible recall gaps and the Portuguese filtered query I tried failed to retrieve relevant results. The evaluation evidence is useful as a rubric check, not a measure of real user outcomes.

### Scope and evidence

I inspected `audit/competitive-intelligence-evolution.md`, the current [SKILL.md](skills/ux-ui-intelligence/SKILL.md), [INDEX.md](skills/ux-ui-intelligence/references/INDEX.md), the retrieval implementation, and the W2 reserved cases and results. I reproduced queries by calling the current graph’s `load_graph()` and `search()` in memory. I did not edit files, delegate, install anything, or run external code.

The report’s W2 section says the candidate failed the no-critical-recall-loss gate and was reverted. The current implementation uses a denominator of `3.0` per query token in `score()` and includes later `section` logic, so it does not appear to be the denominator-24 candidate described in the report. **Revert status: PASS for the reviewed query-scoring change.** The checkout is heavily modified, however, and the report does not identify a specific commit for the revert, so this is a behavioral check, not proof of source-control history.

### Reproduction results

- **PT and EN reserved examples: PARTIAL.** The PT stale-search query returned `UXI-INTENT-FIND`, `UXI-PAT-SEARCH`, `UXI-COMP-SEARCH`, and `UXI-PAT-FILTER`, but missed `UXI-PROB-STALE-SEARCH`. The EN search-versus-browse query returned the decision, but also several search patterns, missed `UXI-FND-IA`, and recommended the search component reference while listing the decision reference as truncated. This matches the reserved results. Sparse targets mean extra results are not necessarily false positives.
- **No match: PASS.** A nonsense query returned no results, no references, and an explicit no-evidence note.
- **Ambiguity: PASS with a usability limitation.** `cards` returned two `ambiguous_candidates` and an ambiguity note. The candidates appeared in the ambiguity field, but `max_results` can limit ordinary results separately, so clients must display the ambiguity field to show all candidates.
- **Contraindications under filters: PASS in the reproduced case.** `bulk deletion` with `types=["component"]`, `max_results=1`, and a 500-character budget still returned the `AVOID_WHEN` guidance to use reversible undo or scoped confirmation. The constraint is deliberately collected independently of result display filters and limits. Its coverage remains sparse: diagnosis reports 29 patterns without a documented contraindication, which the report correctly treats as missing documentation, not proof of safety.
- **Budget: PASS for bounded output, PARTIAL for reference usefulness.** With a 500-character budget, the search consumed exactly 500 characters and listed truncated references. The sole recommended reference was itself truncated. The budget is enforced, but the consumer must honor the truncation notice and open the full reference before relying on it.
- **Portuguese filtered scenario: reproducible recall failure.** `A pessoa precisa apagar mensagens em massa com recuperação da ação` with `types=["component"]`, `max_results=1`, `depth=2` returned no results or contraindications. The English counterpart returned the inbox component and the destructive-action contraindication. This identifies a PT recall weakness for that wording/filter combination, not a general claim about Portuguese support.

### Graph and evaluation limits

The current graph reports 143 nodes, 252 edges, and 14 authored edges. It has no isolated content nodes, but 51 listed content nodes lack authored edges. `diagnose()` found 12 ambiguous aliases and reports 30 patterns without an alternative relation and 29 without a contraindication relation. Generated artifacts were current. These are coverage and maintainability signals, not by themselves retrieval defects.

The W2 reserved results are authored judgments with sparse essential IDs, not complete relevance labels or human outcome data. Their candidate comparison supports the recorded recall-loss decision; it does not establish population precision or prove every extra retrieved item is wrong. I did not rerun the entire evaluation suite, inspect a real UI, or conduct human usability or screen-reader testing.

### Severity and status

**Medium severity, PARTIAL:** the Portuguese filtered miss can hide relevant guidance and the contraindication from a query that appears in-scope. The reserved PT/EN recall misses also show that ranking and query coverage remain limited. I found no reproduced loss of a safety relation when a relevant English result survives filtering, and no evidence of the reverted denominator behavior in current query scoring.

The reports’ remaining W6 methods that were not reproduced here are **NOT TESTED**.