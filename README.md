# UX/UI Intelligence

An original cross-agent skill for human-computer interaction (IHC), UX, UI, accessibility, motion, and design systems. A concise router directs Codex or Claude Code to only the relevant reference module.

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

See [`evals/activation-and-quality.md`](evals/activation-and-quality.md) for behavioral prompts, including large paginated search. See [`CONTRIBUTING.md`](CONTRIBUTING.md) before changing routing or references.

## Sources and license

Original synthesis, released under MIT. No upstream skill text was copied wholesale. See [`SOURCES.md`](SOURCES.md) for references and license notes.
