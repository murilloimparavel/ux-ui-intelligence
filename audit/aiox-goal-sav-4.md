# Revisão do lote 4 — design-squad-sav

Inventário: `aiox-file-review-inventory.csv`, primeiros 15 itens pendentes em ordem alfabética. Comparação feita com `skills/ux-ui-intelligence/SKILL.md`.

## Itens realmente lidos integralmente

| arquivo relativo | classe | decisão |
|---|---|---|
| `ARCHITECTURE.md` | Arquitetura e governança do squad | Ajustar. Tornar o fluxo declarado condicional: a skill manda dimensionar a revisão ao escopo, inspecionar a interface/código disponíveis e explicitar indisponibilidades. O texto atual diz que nenhuma camada pode rodar sem a anterior e define gates mandatórios para todo projeto, o que pode forçar discovery e artefatos fora de escopo. Separar requisitos de qualidade aplicáveis da sequência sugerida. |
| `README.md` | Orientação e quick start | Ajustar. A promessa de que o roteador seleciona agentes, frameworks, checklists e persiste resultados como comportamento automático não é sustentada pela skill; ela instrui análise/design e não concede permissão para alterar arquivos. Descrever roteamento e registro como convenções do squad, condicionados ao pedido e às capacidades disponíveis. Acrescentar instrução para declarar pressupostos, evidências e limites, em linha com a skill. |

## Limites desta rodada

O comando de leitura conjunta foi truncado pelo limite de saída. Não considerei os demais 13 itens como lidos, inclusive quando parte do conteúdo apareceu no trecho truncado. Para cumprir a regra de registrar somente arquivos efetivamente lidos sem truncamento, a tabela contém apenas `ARCHITECTURE.md` e `README.md`. Os 13 restantes, na ordem do inventário, são: `agents/brad-frost.md`, `agents/dan-mall.md`, `agents/dave-malouf.md`, `agents/design-chief.md`, `agents/design-system-architect.md`, `agents/jessica-ux-ui.md`, `agents/nano-banana-generator.md`, `agents/ux-design-expert.md`, `archive/decisions/.gitkeep`, `archive/deprecated-components/.gitkeep`, `archive/design-evolution/evolution-accessibility.md`, `archive/design-evolution/evolution-design-systems.md`, `archive/design-evolution/evolution-design-tools.md`.

O `SKILL.md` foi lido integralmente. Melhorias transversais sugeridas para textos futuros: explicitar observação versus hipótese versus proposta; proibir alegações de validação/investigação não realizada; respeitar pedidos focados em vez de exigir fluxo completo; incluir estados, recuperação, teclado, foco, contraste e movimento reduzido conforme aplicável; evitar prescrições absolutas (por exemplo, número universal de níveis hierárquicos ou métricas-alvo sem evidência contextual).

## Complemento: primeiros 5 pendentes em `projects/`

Conferi no CSV que os itens abaixo têm `squad=design-squad-sav`, `review_status=pending` e caminho iniciado por `projects/`. Cada conteúdo foi aberto individualmente, sem saída truncada. Comparação com a skill já lida acima.

| arquivo relativo | classe | decisão |
|---|---|---|
| `projects/product-redesign/02-exploration.md` | Exploração e seleção de conceito | Ajustar. Manter alternativas como técnica possível, mas não prescrever sempre 2–3 direções nem concept/preference tests sem pergunta decisória clara. A skill orienta escolher método adequado ao risco e não tomar preferência como evidência de usabilidade. Qualificar “não se limitar ao design system” pela necessidade de respeitar convenções existentes, justificando desvios. |
| `projects/product-redesign/03-refinement.md` | Refinamento visual, responsivo e acessível | Ajustar. O conteúdo reúne bons critérios de teclado, foco, contraste e reduced motion, mas universaliza todas as telas, todos os breakpoints e teste com 5–8 pessoas. Tornar aplicabilidade dependente de plataformas, componentes e risco; indicar qual incerteza o teste resolve e não alegar resolução de pain points sem evidência. Documentação de API só para componentes novos aprovados no escopo. |
| `projects/product-redesign/04-handoff.md` | Handoff, colaboração, QA e rollout | Ajustar. Tratar Dev Mode, diffs visuais, office hours diários, A/B, QA por sprint e comunicação de rollout como opções condicionais ao stack, risco, equipe e autorização. A skill não autoriza publicação, contato ou deploy; o documento deve orientar o plano/spec, sem presumir execução. Prescrever inspeção visual/manual e automação disponíveis, explicitando o que não foi verificado. |
| `projects/product-redesign/05-measure.md` | Medição pós-lançamento e iteração | Ajustar. Substituir a cadência fixa de quatro semanas, acompanhamento diário, NPS/SUS e coortes obrigatórias por medidas ligadas às metas e instrumentação existente. Exigir baseline comparável e limites de inferência para antes/depois; não usar teste A/B por rotina nem chamar feedback auto-selecionado de validação representativa. Case study e atualização de design system devem depender de evidência e escopo. |
| `projects/product-redesign/README.md` | Template e critérios de entrada para redesign | Ajustar. Boa orientação contra redesign cosmético e por incrementos; relativizar “todas as decisões devem ser baseadas em dados” para incluir julgamento explícito e evidências qualitativas. Prazos típicos, sponsor e buffer de 20% são heurísticas, não requisitos: rotular como estimativas adaptáveis. Definir como proceder quando dados, recursos ou buy-in não existem, sem bloquear recomendações focadas. |

Os cinco caminhos acima são os primeiros cinco `pending` sob `projects/`, em ordem alfabética. A revisão anterior do lote geral continua limitada aos dois primeiros arquivos integralmente lidos; os demais daquele lote não foram promovidos a “lidos” por este complemento.
