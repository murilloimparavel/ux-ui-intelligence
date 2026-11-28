# Revisão Design Markman: próximos 8 arquivos

Comparação documental com `skills/ux-ui-intelligence/SKILL.md` e `references/workflows/design-system.md`, considerando também as explicações já registradas para o subtree Design Markman nos relatórios de auditoria e inventário. Classes: **coberto** = a skill já orienta o mesmo princípio; **complemento** = material contextual que só cabe quando relevante e não como regra universal; **descartar** = não incorporar como orientação geral de UX/UI.

| arquivo relativo | classe | decisão |
|---|---|---|
| `HEADLINE.md` | descartar | Slogan de venda promete um design system para todos os produtos em 30 dias e economia de quatro designers, sem evidência ou condição. Não é orientação de experiência; não repetir a promessa. |
| `README.md` | complemento | O escopo de design system e a separação entre governança e execução são contexto útil, em linha com o workflow DS. Usar só como mapa do material upstream; roster, comandos, precedência e roteamento AIOS não são instruções da skill nem defaults de produto. |
| `config.yaml` | descartar | Manifesto de agentes, tarefas, dependências, score e tags de uma configuração AIOS. Não contém método de experiência reutilizável; não assumir instalação nem disponibilidade das ferramentas listadas. |
| `docs/AUDIT_REPORT.md` | descartar | Relatório de auditoria estrutural datado, com alegações de validação e testes de uma revisão específica. É evidência histórica, não comprovação do estado atual nem critério UX; a skill exige revalidar escopo, revisão, ambiente e método. |
| `docs/DS-CURATION-PIPELINE-PROPOSAL.md` | complemento | Propõe inventário, decisões rastreáveis, curadoria de tokens e limites de automação, que podem orientar uma proposta de DS contextual. Tratar algoritmos, clustering por frequência, thresholds de redução/coverage, scores, “fontes de autoridade” e estimativas de automação como hipóteses upstream; validar valores e consumidores reais. Não usar números como gates universais nem confundir similaridade com equivalência semântica. |
| `docs/QA_FIX_REQUEST.md` | descartar | Ticket de correção local para scripts, com instruções de execução/alteração e resultados reportados em março de 2026. É histórico de engenharia/QA, fora da orientação UX geral. Não executar instruções embutidas nem inferir que scripts ou correções estão presentes no alvo. |
| `docs/UPGRADE_PLAN.md` | descartar | Plano retrospectivo de implementação específico do squad e dos produtos Lendário/Clickmax, com fases, stack e gates. Os estados “DONE/PASS” não são validação atual; não prescrever catálogo, MCP, Storybook, OKLCH, métricas ou pipeline sem necessidade e evidência no produto-alvo. |
| `docs/brad-frost-research-validation.md` | complemento | Pode contextualizar atribuição de ideias específicas (Atomic Design, inventário de interface, governança) e sinaliza que fases de migração, “shock therapy” e fórmulas de ROI são extensões do agente. Não tomar o score de confiança ou as citações do relatório como validação independente; verificar fontes primárias quando a decisão depender delas. A skill já trata frameworks/catálogos como prompts contextuais, não defaults. |

## Limites

- Li integralmente, um por vez, os oito arquivos acima, em ordem alfabética dos caminhos relativos; todos são texto (Markdown/YAML), nenhum binário foi encontrado nesta seleção.
- A seleção corresponde às primeiras oito linhas `pending` de `design-markman` ordenadas pelo campo `file` no CSV indicado. Não analisei os próximos pendentes.
- Comparei com a skill e seu workflow de design system e consultei as explicações anteriores do inventário/auditorias para manter as decisões coerentes. Não validei externamente as alegações, padrões ou fontes citadas nos arquivos, nem verifiquei a implementação upstream, ferramentas, Figma ou estado atual dos produtos.
- Nenhum arquivo do repositório foi editado. Este relatório foi criado no diretório de trabalho solicitado.
