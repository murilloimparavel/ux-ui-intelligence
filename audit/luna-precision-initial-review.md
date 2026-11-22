## Achados principais

- **C02, falso positivo no topo:** `PAT-INBOX` pontua 88 por correspondências de alias, e `COND-DESTRUCTIVE-ACTION` pontua 87. A busca trata um termo de alias coincidente como sinal forte sem exigir que a intenção principal combine. “bulk actions” e “many records” bastam para puxar conceitos de inbox e ação destrutiva, embora a consulta peça comportamento de tabela ou grade. A penalidade de direção em `SOLVES` não corrige isso porque esses resultados já entram como sementes lexicais.

- **C07, falso positivo de busca:** `INTENT-FIND` e `PAT-SEARCH` aparecem por causa de “clientes” e “pesquisa”, enquanto a consulta trata de pesquisa de usabilidade. O score genérico aceita termos de definição e aliases amplos, sem distinguir “pesquisar para encontrar itens” de “pesquisa com usuários”. A lista de graus classifica esses conceitos como irrelevantes, e o resultado atual os coloca no top 5.

- **C08, falso positivo de fluxo:** `WF-FLOW` entra pela coincidência de “design” e “system” em título/definição, apesar de o caso pedir padrões reutilizáveis, tokens e governança. O próprio parecer do pool registra que modelagem de caminhos e validação de fluxo não são solicitadas. `WF-COMPONENT`, em contraste, é um resultado pertinente, mas fica abaixo de `FND-SYSTEMS`.

## Ranking, filtros e cobertura

- **Pontuações de aliases dominam o ranking:** a correspondência de alias de uma palavra pode chegar a 87, quase o máximo; correspondências de frase chegam a 88. Isso faz conceitos amplos subirem acima de matches com vários termos mais específicos. Em C02, a pertinência principal (`COMP-DATA`, `PAT-DATA-GRID`, `PAT-DATA-TABLE`) aparece atrás dos falsos positivos.
- **Filtros são aplicados depois da expansão e do cálculo de caminhos**, e não restringem a escolha inicial de sementes. `domain`, `types` e `component_type` filtram apenas os resultados finais. Assim, uma semente fora do filtro ainda pode consumir o limite de 12 sementes e afetar quais nós alcançam o conjunto final. `relations` restringe travessias, mas não impede a seleção de sementes que não têm conexão por essas relações.
- **Possível perda de contraindicações essenciais:** `critical_contraindications` só inclui relações `AVOID_WHEN` quando um endpoint já foi selecionado como semente com score ≥65. Um conceito essencial encontrado apenas por travessia, ou com score abaixo de 65, não ativa a recuperação. E o limite de 12 sementes pode excluir um conceito pertinente antes dessa checagem. Isso é um risco estrutural; os resultados apresentados não demonstram uma contraindicação perdida em C02/C07/C08.
- **Evidência não entra no ranking:** a busca pode expor `source_ids` e limitações das fontes, mas o score não considera tipo, escopo ou qualidade da evidência. Um match lexical pode então parecer forte sem a evidência sustentar a recomendação no contexto da consulta.

## Métricas e resultados

Os resultados salvos de busca graduada mostram qualidade desigual, não uma medida completa de qualidade real. A nDCG é explicitamente um proxy: itens não julgados recebem ganho zero no cálculo, sem serem rotulados como irrelevantes, e o ideal é incompleto. `essential_recall_at_10` cobre somente conceitos julgados como essenciais (nota 2). Portanto, a nDCG pode penalizar resultados úteis ainda não julgados, e o recall pode deixar de contar essenciais que não foram incluídos no rubric. Nenhuma das duas mede resultados para usuários.

As médias também escondem falhas claras: C04, C07, C11, C12, C15, C16, C19, C20 e C24 têm listas vazias nos resultados salvos, apesar de critérios essenciais julgados. C02 recupera os itens essenciais, mas contém um irrelevante conhecido no top 5. C08 encontra o conceito de sistemas, porém perde `WF-COMPONENT` entre os dez primeiros. O teste avalia essencial recall e irrelevantes julgados, mas não calcula uma métrica de falso positivo que diferencie um conceito irrelevante conhecido de um item não julgado.

## Correções gerais a considerar

1. Exigir evidência de múltiplos termos específicos para scores altos; reduzir o peso de alias de uma palavra genérica e usar stopwords ou aliases contextualizados para termos ambíguos como “research”, “search”, “design” e “system”.
2. Separar matches diretos de título/alias de matches por definição. Para subir ao topo, favorecer o primeiro grupo e exigir um sinal de intenção compatível; não usar uma correspondência ampla como substituto para a intenção da consulta.
3. Aplicar filtros antes de escolher sementes e antes de limitar a expansão. Definir também, por contrato, se filtros de tipo/domínio limitam resultados ou o grafo inteiro.
4. Recuperar contraindicações a partir dos conceitos finais pertinentes e das relações válidas, com salvaguardas explícitas contra expansão excessiva.
5. Na avaliação, reportar separadamente irrelevantes conhecidos, itens não julgados e essenciais ausentes; revisar os julgamentos de forma independente antes de tratar essas métricas como sinal de qualidade.

## Testes contrastivos sugeridos

- **C02:** comparar a consulta original com “bulk delete messages in a shared inbox” e “compare customer rows in a keyboard accessible data grid with bulk actions”. Esperado: inbox/ação destrutiva deve subir no primeiro caso, grid/tabela no segundo.
- **C07:** contrastar “moderated usability research with customers” com “search customer records and filter results”. Esperado: `FND-RESEARCH` no primeiro; `INTENT-FIND`/`PAT-SEARCH` no segundo.
- **C08:** comparar “reusable design system components, tokens, governance” com “map a user flow and validate workflow states”. Esperado: `WF-COMPONENT` no primeiro; `WF-FLOW` no segundo.
- **Filtros:** executar a mesma consulta com e sem `types`, `domain`, `component_type` e `relations`; confirmar que excluir tipos/domínios não altera a recuperação de outros resultados por efeito do limite de sementes.
- **Contraindicações:** testar um conceito com `AVOID_WHEN` que seja alcançado por travessia, mas não tenha score ≥65 como semente; verificar que a contraindicação continua presente.
- **Casos sem resultado:** reproduzir os nove casos vazios com o mesmo caminho e parâmetros usados pelo avaliador. Um vazio não é evidência de “nenhum conceito aplicável” quando o próprio rubric declara conceitos essenciais.

Não modifiquei arquivos. A tentativa de reprodução por script foi somente leitura; a tentativa inicial com heredoc foi bloqueada pelo sandbox antes de executar.