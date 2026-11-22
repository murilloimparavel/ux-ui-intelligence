## Recomendações

**Observação:** o cenário descreve 200 mil clientes, paginação no servidor, respostas que podem chegar fora de ordem e exclusões cujo resultado pode ficar desconhecido após timeout. Não há evidência sobre latência, campos disponíveis, frequência de uso ou regras de autorização.

**Proposta:** use uma tabela semântica com busca e filtros aplicados no servidor. Mantenha a busca responsiva durante a digitação, com debounce ajustado à latência medida. Ao mudar busca ou filtros, reinicie a página; ordene de forma determinística, com um identificador único como desempate. Cancele requisições antigas quando possível e descarte respostas cuja consulta já não seja a atual. Mostre o estado de carregamento e o resultado correspondente aos critérios vigentes; não deixe dados de uma consulta anterior parecerem resultados atuais.

Mantenha filtros aplicados visíveis, removíveis individualmente e redefiníveis. Em tela estreita, ofereça-os em um painel acessível, mantendo critérios ativos perto dos resultados. Preserve a consulta e os filtros na URL se isso ajudar a voltar à mesma busca após atualizar ou navegar para trás.

## Seleção e exclusão em lote

Defina claramente o escopo da seleção: **itens da página atual** ou **todos os resultados da consulta**. Não trate a seleção da página como seleção dos 200 mil. Se houver ação “selecionar todos os resultados”, apresente-a como uma etapa explícita e informe a quantidade e o escopo antes de permitir a exclusão.

A exclusão é destrutiva e pode ter resultado incerto após timeout. Mostre os itens ou a quantidade afetada antes de confirmar. Se ocorrer timeout, informe que o resultado não foi confirmado; preserve a seleção e ofereça uma forma segura de consultar o estado da operação ou dos registros antes de tentar novamente. Não afirme que a exclusão falhou nem repita automaticamente a operação sem saber se ela pode ser repetida com segurança. O mecanismo de consulta ou repetição depende de capacidades do servidor que não foram especificadas.

## Estados, teclado e movimento

Inclua estados de carregamento, lista vazia, nenhum resultado para os critérios, resultado parcial, erro, falta de permissão, sucesso e recuperação. Em cada estado de erro, explique o que se sabe e ofereça uma ação de recuperação apropriada, como tentar novamente ou ajustar os critérios.

Prefira tabela semântica e navegação normal por teclado. Use um grid interativo apenas se navegação entre células ou edição direta forem necessárias. Garanta nomes e rótulos claros, foco visível, ordem de tabulação previsível, controles de linha acionáveis por teclado e anúncios de resultados e estados de operação para tecnologias assistivas. Verifique reflow e zoom; não dependa de ações disponíveis apenas ao passar o mouse.

Não recomendo animar cada linha: não foi indicada uma necessidade que justifique esse movimento. Use feedback de carregamento e conclusão conciso. Se houver animação, respeite a preferência por movimento reduzido e verifique se ela não atrasa ou confunde a leitura e a operação.

## Verificações

Revise com teclado e leitor de tela, em tela estreita e com zoom, usando dados com nomes longos, campos ausentes, mudanças na lista entre páginas e empates na ordenação. Verifique seleção ao trocar de página, alteração rápida de consulta com respostas fora de ordem, resultados parciais e erros de rede. Para exclusão, verifique os caminhos de sucesso, falha confirmada e timeout com resultado desconhecido, incluindo se a recuperação evita duplicar efeitos.

**Desconhecidos:** campos e regras de busca, comportamento esperado dos filtros, precisão do total, permissões, política de exclusão, suporte do servidor a consulta de operação ou repetição segura, latência e componentes existentes. As referências consultadas orientam os padrões, mas não demonstram que foram testados ou validados neste produto.

Consultei o grafo local, que apontou para as referências de [coleções e grades de dados](skills/ux-ui-intelligence/references/components/collections-and-data-grids.md), [busca e filtragem](skills/ux-ui-intelligence/references/components/search-and-filtering.md) e [entradas e formulários](skills/ux-ui-intelligence/references/components/inputs-and-forms.md), e li também o índice. Não alterei arquivos.