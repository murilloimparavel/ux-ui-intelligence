# Revisão: design-squad-sav/projects (lote 1, 15 arquivos)

Comparação com `skills/ux-ui-intelligence/SKILL.md` e, para o tema de sistema de design, `references/workflows/design-system.md`; avaliação de conteúdo e orientação, sem editar o repositório. Classes: **Divergente** = prescreve metas, decisões ou afirmações incompatíveis com a skill; **Parcial** = útil, mas requer ressalvas/ajustes; **Alinhado** = compatível no escopo lido.

| Arquivo relativo | Classe | Decisão |
|---|---|---|
| `projects/a11y-remediation/00-audit-scope.md` | Divergente | Reescrever como escopo adaptável: não exigir auditoria de todas as páginas, axe em 100%, stack de leitores, 2–4 semanas ou configuração CI. Selecionar rotas/estados e métodos em função de risco, plataforma e acesso; distinguir o que foi testado e desconhecido. Excluir alocação/treinamento como saída universal. |
| `projects/a11y-remediation/01-findings.md` | Divergente | Preservar métodos manuais e consolidação com evidência, mas trocar cobertura universal e “compliance score” por amostra explícita e critérios aplicáveis. Relatar achados com rota/estado, método, ambiente, evidência, impacto hipotético, confiança e limites. Scans automatizados não provam conformidade WCAG. |
| `projects/a11y-remediation/02-prioritization.md` | Divergente | Remover fórmula fixa Impacto × risco legal / esforço, tiers e promessas de prazo de conformidade. Priorizar por impacto documentado, risco aplicável, recorrência comprovada, dependências, custo total e reversibilidade; registrar incerteza sem inventar dados de usuários/personas. Criação de Jira e comunicação são condicionais à tarefa/autorização. |
| `projects/a11y-remediation/03-remediation.md` | Divergente | Não presumir que corrigir DS propaga automaticamente, bloquear PR por threshold global, treinar todo time ou manter score/dashboard. Corrigir primeiro conforme causa/impacto e consumidores observados; definir gates relevantes para o produto, verificar regressões e documentar escopo e limites. |
| `projects/a11y-remediation/04-verification.md` | Divergente | Eliminar alvo “85%+ para AA-” e score como proxy de conformidade. Revalidar achados nos estados/ambiente afetados, reportar critérios e métodos realmente avaliados, pendências e itens não testados. VPAT, usuários de AT, auditoria periódica e celebração somente se pertinentes e acordados. |
| `projects/a11y-remediation/README.md` | Divergente | Atualizar inconsistência WCAG 2.1 vs fases que dizem 2.2; não chamar AAA de recomendação universal, nem impor metas 100%, pass rate, score ou velocidade. Legislação e ferramenta requerem contexto/jurisdição e não se devem atribuir percentuais genéricos de cobertura aos scanners. Transformar fluxo, papéis e métricas em opções proporcionais. |
| `projects/a11y-remediation/audit-findings.md` | Parcial | Bom esqueleto para registrar padrão, escopo, métodos e evidências. Evitar pressupor severidades/impactos por tipo de deficiência ou exigir cinco páginas, duas ferramentas e pares fixos de AT. Incluir rota/estado, passos, ambiente/revisão, observação separada de hipótese e proposta, confiança, resultado de verificação e limites; não inferir população afetada. |
| `projects/a11y-remediation/compliance-report.md` | Divergente | Não emitir declaração de conformidade nem totais/percentuais por critério sem avaliação que sustente cada claim. Revisar referência WCAG e critérios aplicáveis; template inclui recorte incompleto de critérios, então não deve parecer checklist integral. Ferramentas/tecnologias e versões são campos de evidência real; VPAT/legal só quando aplicável, com limites claros. |
| `projects/a11y-remediation/prioritization-matrix.md` | Divergente | Remover pesos, escalas e limiares P0–P3 apresentados como universais; a escala de esforço invertida e a fórmula do fluxo principal também não são equivalentes. Usar ordenação justificada por usuário/risco/evidência, dependências e custo; valores desconhecidos ficam explícitos, sem score de precisão aparente. |
| `projects/a11y-remediation/remediation-tracker.md` | Parcial | Tracker de status, responsável, dependência e verificação pode ser útil se o projeto precisar. Não impor sprints/quantidades de exemplo, progresso por princípio, métricas de velocidade, checklist de browsers/AT ou status “resolvido” sem evidência. Vincular status a revisão, método, ambiente, resultado e limites; “não aplicável” exige reavaliação registrada. |
| `projects/design-sprint/00-challenge.md` | Parcial | Enquadrar desafio e participantes ajuda, mas não fixar 5 dias, 5–7 pessoas, teste de cinco usuários, sala física e logística/material. Formular desafio com base em dados disponíveis, marcar hipóteses, adaptar formato/disponibilidade e não tratar meta numérica de exemplo como resultado previsto. |
| `projects/design-sprint/01-understand.md` | Parcial | Manter entendimento compartilhado e mapa apenas se ajudam no problema. Lightning talks, consenso, 5–15 passos, votação por pontos e decisão unilateral do Decider não são universais; distinguir evidência de stakeholder de pesquisa com usuários, incluir estados/limites e registrar hipótese/decisão e responsável. |
| `projects/design-sprint/02-sketch.md` | Parcial | Divergir e explorar opções pode servir, mas impor demos, tempos, Crazy 8s, exatamente três painéis e 5–7 sketches não atende toda tarefa. Oferecer técnicas como opções, usar referências pertinentes sem presumir análise competitiva e dimensionar artefatos ao fluxo/escopo. |
| `projects/design-sprint/03-decide.md` | Divergente | Heat-map/dot voting e supervoto do decisor não demonstram qual solução é melhor; não fixar 10–15 quadros nem copiar texto “real” sem evidência/contexto. Comparar alternativas com critérios do usuário/tarefa, risco, restrições e evidência; manter dúvidas explícitas e storyboard proporcional. |
| `projects/design-sprint/04-prototype.md` | Parcial | Alinhado a prototipar para aprender e testar fluxo, mas não exige protótipo completo em um dia, divisão de papéis, dados “realistas” ou cinco usuários. Usar dados não sensíveis e conteúdo fornecido/rotulado; prototipar estados críticos e definir validação proporcional, sem alegar validação antes dos testes. |

## Arquivos lidos integralmente

- `projects/a11y-remediation/00-audit-scope.md`
- `projects/a11y-remediation/01-findings.md`
- `projects/a11y-remediation/02-prioritization.md`
- `projects/a11y-remediation/03-remediation.md`
- `projects/a11y-remediation/04-verification.md`
- `projects/a11y-remediation/README.md`
- `projects/a11y-remediation/audit-findings.md`
- `projects/a11y-remediation/compliance-report.md`
- `projects/a11y-remediation/prioritization-matrix.md`
- `projects/a11y-remediation/remediation-tracker.md`
- `projects/design-sprint/00-challenge.md`
- `projects/design-sprint/01-understand.md`
- `projects/design-sprint/02-sketch.md`
- `projects/design-sprint/03-decide.md`
- `projects/design-sprint/04-prototype.md`

Skill comparado: `skills/ux-ui-intelligence/SKILL.md` e `skills/ux-ui-intelligence/references/workflows/design-system.md` (workflow relevante à comparação).
