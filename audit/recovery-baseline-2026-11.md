# Recovery baseline: UX/UI Intelligence (2026-11)

## Scope and method

This note compares the available local checkout with the published `main` history and records which earlier work could be recovered. It does not claim access to deleted temporary checkouts or reports.

## Published baseline

- Branch: `main`
- Baseline commit: `c1c8d551689f807b88dba18bad939ea39ab98483` (`Improve graph retrieval evidence`)
- At inspection, local `main` matched `origin/main` and had no pre-existing tracked or untracked changes.
- The published activation-and-quality inventory ended at EVAL-39.
- The source history includes the original skill (`009eac8`), a knowledge and graph expansion (`8737949`), the comparative audit and follow-up work (`9dab234`), graph safety/navigation (`3ec006c`), and the current graph retrieval evidence work (`c1c8d55`).

## Recoverability findings

The former temporary goal checkout `/tmp/ux-ui-intelligence-goal`, an installed copy under `~/.codex/skills/ux-ui-intelligence`, and previous temporary audit artifacts were not present in the available environment. No extra worktree or uncommitted checkout containing the missing changes was found. Git history was available and preserved; no published commit was reset, amended, or rewritten.

Therefore, this recovery distinguishes:

1. **Recovered from published Git history:** the current skill, references, graph behavior, prior evaluations through EVAL-39, and audit trail already present on `main`. These were retained as the base; no historical files needed cherry-picking.
2. **Reconstructed from the user's instructions and conversation:** routing examples and evaluation cases EVAL-40 through EVAL-52, README inventory count, concise graph-query routing guidance, and guidance to provide a useful behavior recommendation when implementation access is missing. These are new working-tree changes, not byte-for-byte recovery from the unavailable checkout.
3. **Not recoverable:** exact contents of the absent temporary checkout and its reports, any unpublished changes not represented in Git or the surviving conversation, and behavioral run outputs from that checkout.

## Change inventory

| File | Change | Provenance | Status |
| --- | --- | --- | --- |
| `skills/ux-ui-intelligence/SKILL.md` | Sharpen activation for user-facing behavior, design-system/token work, visual refinement and critique; clarify compact graph queries and fallback; answer usefully when source/runtime access is missing. | Reconstructed from the latest user goal and conversation. | Working-tree change |
| `evals/activation-and-quality.md` | Add EVAL-40..52 for visual direction, scope boundaries, rendered UI evidence, search behavior, graph query precision, design-token diagnosis and backend-token negative routing. | Reconstructed from scenarios and requirements in conversation. | Documented scenarios only; none executed |
| `README.md` | Update scenario inventory from 39 to 52 documented cases. | Derived from the added cases. | Working-tree change |
| `audit/recovery-baseline-2026-11.md` | Record baseline, recoverability and provenance. | Created in this recovery step. | Working-tree change |
| `evals/codex-forward-evaluation.md` | Retain the published in-session self-evaluation record unchanged. | Restored byte-for-byte from baseline commit `c1c8d55`. | Preserved history; not new behavioral evidence |
| `evals/codex-forward-evaluation-protocol.md` | Add a gated protocol for the future real Codex/Luna evaluation. | Prepared from goal requirements and existing evaluation contracts. | Protocol only; no behavioral execution |

## Baseline deterministic QA

Before editing, the published baseline passed:

- `python3 scripts/validate_skill.py`
- `python3 -m unittest discover -s tests -v` (53 tests)
- `python3 skills/ux-ui-intelligence/scripts/knowledge_graph.py build --check`
- Codex skill-format `quick_validate.py`
- `git diff --check`

These are baseline results, not results for the current working-tree changes. Current-tree checks are recorded separately in the final report.

## Evaluation boundary

No real behavioral test of Codex was run in this step. EVAL-01..52 remain specifications unless a particular case is explicitly described elsewhere as executed. This recovery does not claim a real-model pass, skill activation observation, reference-loading observation, browser inspection, usability study, or independent expert review.

## Current recovery QA

The final working tree passed:

- `python3 scripts/validate_skill.py`
- `python3 -m unittest discover -s tests -v` (53 tests)
- `python3 skills/ux-ui-intelligence/scripts/knowledge_graph.py build --check`
- Codex skill-format `quick_validate.py`
- `git diff --check`
- Evaluation inventory check: 52 unique IDs, ordered EVAL-01 through EVAL-52; EVAL-40..52 explicitly marked as documented and not executed.
- Historical record check: `evals/codex-forward-evaluation.md` is unchanged from baseline commit `c1c8d55`; the future protocol is a separate file.

Independent review: GPT-6 Luna initially identified a real history-preservation defect in an intermediate draft. The published evaluation record was restored and the protocol separated. Final re-review: **PASS**. Luna verified the historical file against baseline `c1c8d55`, checked the EVAL-40..52 sequence and non-execution labels, confirmed routing/protocol consistency, and found no remaining material inconsistency in scope. The first finding was not hidden.

## Next-stage gate

Start real Codex evaluation only after the final Luna review confirms the recovery/provenance correction, and the reviewer has no unresolved high-severity finding. Freeze the chosen evaluation cases and rubric, use clean Codex sessions, record model/host and observable activation/retrieval evidence, and report each outcome with `PASS`, `PARTIAL`, `FAIL`, or `NOT TESTED`. This recovery step intentionally stops before those behavioral runs.
