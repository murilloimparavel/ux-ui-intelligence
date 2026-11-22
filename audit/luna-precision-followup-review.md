## Achados

- A consulta `intent=UXI-INTENT-TRIAGE`, `depth=1`, `max_results=1`, `types=[intent]` retornou **Triage and act on work** (`UXI-INTENT-TRIAGE`). Apesar do limite e do filtro, também preservou a contraindicação ligada ao padrão de inbox: para ações destrutivas ou que afetem muitos registros, usar desfazer reversível ou confirmação explícita com escopo (`SRC-004`).
- `sem resultados` priorizou **Empty state** (`UXI-STATE-EMPTY`), seguido de **Search and filtering** e **Find a specific item**. O foco em português aparece em aliases como `sem resultados`; também surgiram padrões de busca e filtros. Não apareceu contraindicação para essa consulta.
- `customer table/grid bulk` trouxe primeiro **Interactive data grid**, **Semantic data table** e **Collections and data grids**. `inbox bulk delete` trouxe **Shared inbox and triage queue** e a condição de ação destrutiva; a contraindicação também apareceu no campo próprio de contraindicações críticas.
- A consulta composta `search research` recuperou **Find a specific item**, **Search field**, **Search and filtering** e **Research and validation**, entre outros. A busca encontrou os dois temas, mas não mostrou uma relação explícita entre busca e pesquisa; os nós principais vieram sem caminho entre si.

## Contexto possivelmente omitido

Na consulta de intenção, não desapareceu a contraindicação crítica, embora `max_results=1` e `types=[intent]` limitem os resultados exibidos. Na busca composta, `max_results=12` não impediu os dois tópicos principais de aparecerem. Já a consulta ampla sobre clientes e ações em lote trouxe também alguns resultados de inbox com pontuação baixa, sinal de que o termo genérico “bulk” pode misturar contextos. Limites de resultados podem ocultar itens de menor classificação.

## Limitações

Usei a função Python `search` do grafo carregado de `taxonomy.json`; a consulta de intenção usou o ID estável. A recuperação é lexical e determinística, não mede relevância como probabilidade. Assim, encontrar ambos os temas em `search research` não prova que a consulta composta preservou todas as relações ou orientações documentadas. Não alterei arquivos.