# Revisão design-squad-sav, lote 12

Critério: comparação com `skills/ux-ui-intelligence/SKILL.md` (roteamento por tarefa, análise baseada em evidência, estados relevantes, acessibilidade, sistema de design, revisão e handoff). Os oito documentos foram escolhidos entre os pendentes `docs/`, em ordem alfabética, priorizando documentação conforme a instrução. Li o conteúdo integral dos oito arquivos listados abaixo e a skill integral (52 linhas). As colunas assessment/evidence do inventário estavam vazias para os arquivos; não havia explicações anteriores nesses registros. Não alterei o repositório.

| arquivo relativo | classe | decisão |
|---|---|---|
| docs/accessibility-policy.md | Complementar / política operacional | Manter fora da skill. Define alvos, papéis, checklists e cadência de auditoria organizacional. Alinha-se ao requisito da skill de considerar teclado, foco, contraste, reflow e movimento reduzido, mas vários números legais/targets são contexto local e sujeitos a validação; não promover como regra universal da skill. |
| docs/agent-roles-guide.md | Complementar / organização | Manter fora. Define responsabilidades e entregáveis internos (designer, researcher, writer, DS engineer, ops e lead). A skill já disciplina escopo/roteamento e delegação quando autorizada; esta taxonomia não precisa ser replicada. |
| docs/changelog.md | Registro operacional / histórico | Manter fora. Histórico e formato de mudanças do squad não acrescentam orientação reutilizável à skill. Datas e métricas são evidência do contexto local, não regras gerais. |
| docs/contribution-guide.md | Complementar / governança e contribuição | Manter fora. Traz canais, RFCs e processo do Design System local. A skill já direciona solicitações de design system ao workflow dedicado e estabelece limite de autorização; não incorporar processos de Slack, aprovação, crédito ou prazos locais. |
| docs/cross-squad-integration-guide.md | Complementar / coordenação organizacional | Manter fora. Modelo de alocação, SLAs, canais e resolução de conflitos são acordos do squad. A skill contempla handoffs e convenções do projeto sem prescrever estruturas organizacionais ou metas de prazo. |
| docs/design-review-standards.md | Complementar / processo local com sobreposição | Manter fora. Critérios de usabilidade, consistência, acessibilidade, viabilidade, completude e feedback observação-impacto-sugestão complementam a revisão; a skill já pede evidência, estados relevantes e revisão proporcional, com rota para workflow `review-interface`. Frequências, pesos, escalação, votação e template são locais. |
| docs/design-system-governance.md | Complementar / governança local com sobreposição | Manter fora. Ciclo de vida, comitê, semver e critérios de inclusão são políticas do Design Squad. A skill já aponta para `design-system` e explicita limites de escopo e governança ao usar material vendorizado; não transportar thresholds, reuniões ou aprovações locais. |
| docs/faq.md | Derivado / referência cruzada | Manter fora. Reitera conteúdo de integração, governança, reviews, acessibilidade e handoff; contém instruções contextuais de ferramentas/canais. A skill deve continuar sendo a orientação compacta de roteamento, apontando referências apropriadas sem absorver FAQ ou fatos locais. |

## Limites

- Escopo limitado aos oito documentos acima, selecionados da área `docs/`; não revisei os demais arquivos pendentes nem validei afirmações legais, metas, SLAs ou ferramentas externamente.
- “Manter fora” significa que não identifiquei conteúdo adequado para incorporar à skill geral. Os documentos podem ser úteis como material local da squad.
- Os textos descrevem regras e organizações presumidas; a leitura não confirma que estejam vigentes nem que os processos sejam executados.
