# UX/UI Intelligence

An original cross-agent skill for human-computer interaction (IHC), UX, UI, accessibility, motion, and design systems. A concise router and reference index direct Codex or Claude Code to the smallest useful set of foundations, component patterns, decision matrices, and workflows.

## Repository map

- `skills/ux-ui-intelligence/` is the installable skill bundle: its `SKILL.md` routes work to canonical references, taxonomy, generated graph data, and the graph retrieval tool.
- `scripts/` contains repository-level validation and evaluation runners. The installable retrieval command lives separately at `skills/ux-ui-intelligence/scripts/`.
- `tests/` checks bundle structure, links, taxonomy, and retrieval behavior; `tests/fixtures/` preserves compatibility data used by those checks.
- `evals/` holds evaluation prompts, datasets, baselines, and recorded results. The data supports repeatable, bounded comparisons, not claims about user outcomes.
- `audit/` keeps the design history, independent reviews, and QA evidence behind the current bundle and its limitations.
- Root documentation explains usage and contribution practices: [`CONTRIBUTING.md`](CONTRIBUTING.md) covers changes and validation, while [`SOURCES.md`](SOURCES.md) records attribution and source limits. [`LICENSE`](LICENSE) states the project license.

## Português

Ajuda a pesquisar necessidades, mapear jornadas, estruturar informação, desenhar interações e interfaces, avaliar acessibilidade e criar motion com propósito. Responde no idioma da pessoa e distingue evidência observada, interpretação e proposta. Não substitui pesquisa com usuários nem autoriza mudanças ou publicação por conta própria.

## English

Helps research user needs, map journeys, structure information, design interactions and interfaces, review accessibility, and create purposeful motion. It responds in the user's language and distinguishes observed evidence, interpretation, and proposals. It does not replace user research or authorize changes or publication by itself.

## Install | Instalação

Requires a recent GitHub CLI with `gh skill install`. These commands install for the user; use `--scope project` for a project-specific installation. Start a new agent session after installation.

```bash
# Codex
gh skill install murilloimparavel/ux-ui-intelligence ux-ui-intelligence --agent codex --scope user

# Claude Code
gh skill install murilloimparavel/ux-ui-intelligence ux-ui-intelligence --agent claude-code --scope user
```

Manual install: clone this repository and copy the entire `skills/ux-ui-intelligence/` folder, including `references/`.

| Host | User scope | Project scope |
| --- | --- | --- |
| Codex | `~/.agents/skills/ux-ui-intelligence/` | `<project>/.agents/skills/ux-ui-intelligence/` |
| Claude Code | `~/.claude/skills/ux-ui-intelligence/` | `<project>/.claude/skills/ux-ui-intelligence/` |

Both hosts use the standard `SKILL.md` format. The skill does not assume Claude plugins, hooks, or host-specific tool names.

## QA

```bash
python3 scripts/validate_skill.py
python3 -m unittest discover -s tests -v
```

See [`skills/ux-ui-intelligence/references/INDEX.md`](skills/ux-ui-intelligence/references/INDEX.md) for direct routes, [`skills/ux-ui-intelligence/references/taxonomy.json`](skills/ux-ui-intelligence/references/taxonomy.json) for stable concept IDs and ownership, and [`evals/activation-and-quality.md`](evals/activation-and-quality.md) for 52 documented behavioral scenarios, including negative routing cases. See [`evals/graph-retrieval.md`](evals/graph-retrieval.md) for graph-search evaluation and [`audit/knowledge-graph-report.md`](audit/knowledge-graph-report.md) for architecture, limitations, and QA notes. See [`CONTRIBUTING.md`](CONTRIBUTING.md) before changing routing or references.

## Sources and license

Original synthesis, released under MIT. No upstream skill text was copied wholesale. See [`SOURCES.md`](SOURCES.md) for references and license notes.

## Knowledge graph retrieval

For a focused task, follow the reference routes in the index. For a journey spanning several components or a decision with competing trade-offs, the bundled standard-library Python tool can search the skill's curated graph and return bounded canonical references:

```bash
cd skills/ux-ui-intelligence
python3 scripts/knowledge_graph.py search --query "bulk triage undo" --depth 2 --max-docs 4
python3 scripts/knowledge_graph.py explain UXI-PAT-INBOX
python3 scripts/knowledge_graph.py path UXI-PAT-SEARCH UXI-PROB-STALE-SEARCH
python3 scripts/knowledge_graph.py section UXI-PAT-DATA-GRID
python3 scripts/knowledge_graph.py section UXI-PAT-DATA-GRID --heading "Data-grid behavior"
python3 scripts/knowledge_graph.py diagnose
```

Search scores are deterministic ranking heuristics, not confidence values. Typed relationships include their context and source IDs; legacy ambiguous links are preserved but are not treated as verified graph edges. The taxonomy is the structured source of truth, Markdown remains the detailed guidance, and generated graph files are checked for freshness. If graph search is unavailable, use `references/INDEX.md` directly.

`section` re-resolves headings from current Markdown at read time, applies a bounded character limit, and returns a replayable `SEC:<reference>#<heading-slug>` ID. `path` follows the relation registry's direction semantics and reports when a symmetric relation is traversed opposite its stored orientation. `diagnose` reports graph health and documentation gaps; a missing contraindication edge means “not documented,” not “safe.” See [`audit/graphify-comparison-report.md`](audit/graphify-comparison-report.md) for the sixth evolution's design comparison, benchmark, observed results, and limits.

The retrieval evaluation records curated test scenarios and observed results. These results measure routing against those expected sets only. They are not a user study or proof that Codex will always select or apply the right guidance.
