## Resumo

A avaliação atual reproduz uma queda de precisão em relação ao baseline salvo: **0,813 → 0,507** na média dos dez casos, enquanto o recall no top 5 sobe de **0,967 para 1,0**. Isso descreve o gabarito atual, mas não demonstra, sozinho, que os resultados extras sejam irrelevantes. O próprio eval diz que os conceitos esperados são apenas os necessários para encaminhar às referências, não todos os conceitos úteis tratados nelas.

Não consegui executar `python3 scripts/evaluate_graph_retrieval.py` até o fim: ele tenta gravar `evals/graphify-evolution-results.json` e recebeu `PermissionError` porque o workspace está somente para leitura. Reproduzi as buscas em memória, sem gravar, para classificar os cinco resultados de cada GQ.

**Legenda:** diretamente relevante = atende explicitamente à tarefa ou ao problema; contextual = ajuda a orientar ou encaminhar, mas não é núcleo da consulta; irrelevante = relação fraca com a intenção expressa.

## Classificação dos cinco primeiros

| Caso | Cinco primeiros, na ordem retornada |
|---|---|
| **GQ-01** Inbox, triagem, ações em lote, desfazer | 1. `UXI-PAT-INBOX` — **diretamente relevante**: fila compartilhada com triagem e recuperação. 2. `UXI-COND-DESTRUCTIVE-ACTION` — **diretamente relevante**: a consulta inclui ação em lote e undo. 3. `UXI-INTENT-TRIAGE` — **diretamente relevante**: corresponde à tarefa de revisar e agir sobre trabalho. 4. `UXI-COMP-INBOX` — **contextual**: rota ampla para a família inbox. 5. `UXI-PAT-NOTIFICATION-INBOX` — **contextual**: caixa de notificações pode apoiar triagem, mas não é necessariamente a inbox de trabalho descrita. |
| **GQ-02** Resultados de busca obsoletos, corrida, paginação | 1. `UXI-PROB-STALE-SEARCH` — **diretamente relevante**: descreve respostas fora de ordem. 2. `UXI-COMP-SEARCH` — **contextual**: componente que resolve o problema; é uma rota útil. 3. `UXI-PAT-SEARCH` — **diretamente relevante**: busca é o padrão em questão e sua aresta `SOLVES` liga ao problema. 4. `UXI-INTENT-FIND` — **contextual**: intenção ampla de localizar itens. 5. `UXI-PAT-FILTER` — **contextual**: relacionado a restringir resultados, embora a consulta enfatize corrida e paginação. |
| **GQ-03** Validação de formulário e recuperação de erro | 1. `UXI-INTENT-COMPLETE-FORM` — **diretamente relevante**. 2. `UXI-PAT-ERROR-SUMMARY` — **diretamente relevante**: resume e encaminha erros para correção. 3. `UXI-COMP-FORMS` — **contextual**: família ampla, inclui configurações e permissões. 4. `UXI-COMP-INPUTS` — **diretamente relevante**: controles, validação e submissão. 5. `UXI-STATE-ERROR` — **diretamente relevante**: recuperação de falha é parte explícita da consulta. |
| **GQ-04** Tabela, grid, seleção, teclado | 1. `UXI-PAT-DATA-TABLE` — **diretamente relevante**: padrão de tabela semântica. 2. `UXI-COMP-DATA` — **contextual**: rota abrangente para coleções e grids. 3. `UXI-PAT-DATA-GRID` — **diretamente relevante**: grid interativo e navegação por teclado. 4. `UXI-DEC-CHART` — **irrelevante**: sobre escolha de gráficos; a palavra “data” parece ter atraído o resultado. 5. `UXI-DEC-CARDS-TABLE` — **contextual**: comparação entre cards e tabela pode ajudar a escolher o formato, ainda que a consulta não mencione cards. |
| **GQ-05** Dashboard, gráfico, interpretação de dados | 1. `UXI-INTENT-INTERPRET-DATA` — **diretamente relevante**. 2. `UXI-PAT-CHART` — **diretamente relevante**. 3. `UXI-PAT-DASHBOARD` — **diretamente relevante**: dashboard é explícito e organiza medidas para decisões. 4. `UXI-COMP-CHARTS` — **contextual**: rota à família que contém os padrões pedidos. 5. `UXI-COMP-DATA` — **contextual**: coleções de dados podem servir como alternativa para lookup/comparação, mas a consulta não pede tabela. |
| **GQ-06** Menus, navegação, command palette | 1. `UXI-COMP-NAV-PATTERNS` — **diretamente relevante**: cobre explicitamente navegação, menus e command palettes. 2. `UXI-PAT-COMMAND-PALETTE` — **diretamente relevante**. 3. `UXI-PAT-MENU` — **diretamente relevante**. 4. `UXI-COMP-NAV` — **contextual**: navegação e overlays são uma rota mais geral. 5. `UXI-PAT-NAVIGATION` — **diretamente relevante**: navegação está no enunciado. |
| **GQ-07** Configurações, permissões, acesso, segurança | 1. `UXI-COMP-FORMS` — **diretamente relevante**: título inclui settings e permissions. 2. `UXI-INTENT-MANAGE-ACCESS` — **diretamente relevante**. 3. `UXI-PAT-PERMISSIONS` — **diretamente relevante**. 4. `UXI-DEC-FORMS` — **contextual**: guia de decisão cobre permissões e recuperação. 5. `UXI-PAT-SETTINGS` — **diretamente relevante**: configurações persistentes são explicitamente pedidas. |
| **GQ-08** Movimento reduzido e acessibilidade | 1. `UXI-INTENT-REDUCE-MOTION` — **diretamente relevante**. 2. `UXI-PAT-MOTION` — **diretamente relevante**. 3. `UXI-FND-MOTION` — **diretamente relevante**: rota de fundamento para movimento e redução. 4. `UXI-DEC-MOTION` — **diretamente relevante**: guia para escolher movimento ou estado estático. 5. `UXI-DEC-FORMS` — **irrelevante**: a relação lexical com “accessibility”/permissões é fraca para esta consulta. |
| **GQ-09** Convidar equipe, conceder função, permissões, jornada | 1. `UXI-INTENT-MANAGE-ACCESS` — **diretamente relevante**. 2. `UXI-PAT-PERMISSIONS` — **diretamente relevante**. 3–5. Sem resultado: a busca retorna apenas dois conceitos. |
| **GQ-10** Menos cliques versus exclusão segura em lote | 1. `UXI-COND-DESTRUCTIVE-ACTION` — **diretamente relevante**. 2. `UXI-PAT-INBOX` — **contextual**: a conexão com ações em lote e undo é útil, mas a consulta não diz que o produto é uma inbox. 3–5. Sem resultado: a busca retorna apenas três conceitos. |

## Falhas concretas de ranking

- **GQ-04 inclui um resultado claramente fora do tema:** `UXI-DEC-CHART` aparece com score 52, provavelmente pela correspondência com “data”. É o falso positivo mais inequívoco entre os 50 itens.
- **GQ-08 tem um resultado fora do tema no top 5:** `UXI-DEC-FORMS`, score 47, em uma consulta sobre movimento reduzido e acessibilidade.
- **GQ-01 dá vantagem à expansão sobre a correspondência direta:** `UXI-PAT-INBOX` começa com score 88 e, pela aresta `AVOID_WHEN`, `UXI-COND-DESTRUCTIVE-ACTION` chega ao score 87; ambos ficam à frente de `UXI-INTENT-TRIAGE` (81), mesmo que “triage” seja um termo explícito. A relação ajuda a recuperar o risco de exclusão, mas a posição não reflete apenas força lexical.
- **Scores iguais são desempatatados por ID**, em `results.sort(key=lambda x: (-score, depth, id))`. Em GQ-05, dashboard e chart empatam em 81 e a ordem alfabética por ID decide qual vem primeiro. Essa regra é determinística, mas não representa melhor correspondência.
- **Resultados expandidos herdam quase toda a pontuação do nó de origem.** A penalidade da aresta é `int(20 * (1 - weight))`; com pesos altos, o desconto pode ser pequeno. Isso favorece conceitos ligados por grafo apesar de uma correspondência lexical limitada.
- **A lista de documentos pode mascarar o ranking de conceitos.** Em GQ-03, o resultado `UXI-PAT-ERROR-SUMMARY` encaminha tanto para formulários quanto para notificações, enquanto `UXI-COMP-FORMS` e `UXI-COMP-INPUTS` também aparecem. A avaliação do resultado salvo reporta referências extras. O conceito pode ser pertinente, mas uma referência associada a ele não se torna automaticamente necessária para cada consulta.
- **Não há corte de relevância calibrado:** `score >= 40` admite resultados fracos, e `max_results` pode preencher a lista com itens de baixa correspondência. As notas corretamente dizem que score não é probabilidade, mas o ranking ainda o usa como se diferenciasse adequadamente resultados relevantes de marginais.
- **GQ-09 não recupera `UXI-COMP-COLLABORATION`** nem a referência de colaboração, apesar de “invite team” e “journey”. O conjunto de conceitos da consulta aponta sobretudo para acesso/permissões; a segunda referência esperada no gabarito é plausível para a tarefa de convite, mas não há resultado recuperado que a sustente.

## O gabarito e a leitura da regressão

O gabarito GQ limita os conceitos esperados ao mínimo de encaminhamento. Logo, vários resultados avaliados como “falsos positivos” são, na inspeção, diretamente relevantes ou contextuais: por exemplo, `UXI-INTENT-TRIAGE` em GQ-01, `UXI-COMP-INPUTS` em GQ-03 e `UXI-PAT-DASHBOARD` em GQ-05.

Também há diferenças que merecem medição, não presunção: `UXI-DEC-CHART` em GQ-04 e `UXI-DEC-FORMS` em GQ-08 parecem irrelevantes; `UXI-PAT-FILTER` em GQ-02 é contextual; `UXI-PAT-INBOX` em GQ-10 é mais discutível, mas seu vínculo curado com ações destrutivas e recuperação oferece uma razão concreta para aparecer.

Assim, parte da queda de precisão é **efeito do rubric incompleto**, e parte são **falsos positivos reais e expansão demasiado permissiva**. A precisão binária atual não separa as duas coisas.

## Correções gerais e riscos para recall

- Medir **relevância graduada**, com julgamento independente: diretamente relevante, contextual e irrelevante. Reportar nDCG ou métricas graduadas junto de precisão/recall binários. Manter o gabarito de encaminhamento como uma métrica separada.
- Dar mais força a correspondências específicas em título/alias do que a tokens genéricos de definição. Considerar tipo, distinção de intenção e correspondência de frase para evitar “data” aproximar gráfico de tabela.
- Penalizar a expansão por relação de acordo com seu tipo e sua direção, e incorporar força da aresta ou qualidade da evidência ao score. Uma relação `AVOID_WHEN` pode ser importante como contraindicação, mas não deveria promover automaticamente um conceito ao topo da lista principal.
- Rever a seleção e ordenação de referências por necessidade da consulta, não apenas pelo maior score de qualquer conceito associado. Reter uma indicação clara para referências relevantes omitidas ou truncadas.
- Usar um desempate semântico depois do score, como correspondência direta antes de nó alcançado por expansão, e penalizar caminhos mais fracos. O ID pode continuar como último desempate estável.
- Evitar resolver o problema apenas elevando o limiar ou reduzindo `max_results`: isso pode remover precisamente os conceitos contextuais úteis e reduzir recall em consultas compostas, como GQ-03, GQ-05 e GQ-09.
- Preservar resultados contextuais com marcação ou seção separada, em vez de descartá-los. Isso mantém acesso a contraindicações e alternativas sem misturá-los a correspondências centrais.

## A skill e recomendações de A/B

A skill **não parece tender a sugerir A/B indevidamente**. Ela diz explicitamente: “Do not default to an A/B test”, e recomenda revisão direta, checagem técnica, observação de tarefas ou pesquisa conforme a decisão. Também condiciona experimentos controlados a haver randomização e evidência de resultado crível e viável. O índice da skill usa matrizes de decisão quando há uma escolha real.

Para escolher proporcionalmente: usar revisão heurística ou técnica para problemas de conformidade e falhas óbvias; observar tarefas representativas quando a questão é compreensão, erros ou recuperação; fazer pesquisa qualitativa quando as razões e necessidades estão incertas; reservar A/B para uma decisão de produto com alternativas viáveis, tráfego suficiente, métrica ligada ao resultado da tarefa e risco de exposição controlável. Uma diferença visual pequena ou um padrão já claramente contrário a acessibilidade não precisa de A/B para ser resolvido.

## Próximos testes

- Incluir consultas compostas e termos polissêmicos, em português e inglês, com casos como “data table/grid” e “motion accessibility/forms”.
- Avaliar sinônimos, consultas curtas e palavras raras junto a termos genéricos, além de erros de digitação e consultas sem match.
- Testar consulta com múltiplos domínios para ver se retorna as rotas essenciais sem trazer demasiadas referências.
- Fazer julgamento cego dos top 10 por revisores, permitindo contextual como categoria própria; medir concordância entre revisores.
- Cobrir tipos de relação e expansão em sentidos diferentes: `SOLVES`, `SUPPORTS_INTENT`, `AVOID_WHEN`, incluindo limites de profundidade.
- Adicionar regressões para ordenação de scores iguais e para promoção indevida de nós por arestas de alta conectividade.
- Testar recuperação de contra-indicações separadamente do ranking central, para confirmar que reduzir ruído não oculta alertas de segurança.