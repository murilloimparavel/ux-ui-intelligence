# Contributing

Contributions that improve routing, clarity, evidence discipline, or cross-agent compatibility are welcome.

## Before opening a change

- Keep the root `SKILL.md` concise. Put conditional depth in the relevant reference module.
- Add a reference only when it changes decisions for a real use case.
- Mark observation, interpretation, and recommendation distinctly.
- Link authoritative sources for standards, platform behavior, or research claims. State limits where evidence is contested or context-dependent.
- Write original synthesis. Do not paste long excerpts from books, standards, paid materials, or other skills. Preserve attribution and third-party license notices for any material included.
- Include positive and negative activation cases when changing routing or scope.
- Avoid host-specific tool assumptions unless a clearly labeled adapter is added.

## Validate

Run from the repository root:

```bash
python3 scripts/validate_skill.py
python3 -m unittest discover -s tests -v
```

For behavioral changes, evaluate the relevant prompts in `evals/activation-and-quality.md` in the target agent host. Report the host, prompt, expected route, observed behavior, and any limitations. Structural checks do not replace this evaluation.
