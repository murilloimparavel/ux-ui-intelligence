## Recomendação

Trate a lista como uma coleção grande e mutável, com busca, filtros e seleção aplicados no servidor. Mantenha paginação explícita: ela dá posição previsível e facilita voltar a resultados. Ordene de forma determinística, com um identificador único como desempate.

### Busca, filtros e paginação

- Use um campo de busca simples, com escopo e ação de limpar visíveis. Ao digitar, mantenha o campo responsivo e indique que a consulta atualizou resultados.
- Cancele pedidos antigos quando possível. Como respostas podem chegar fora de ordem, aceite uma resposta só se a chave da consulta, filtros e página ainda for a atual.
- Aplique busca e filtros no conjunto autorizado inteiro, nunca apenas na página visível. Ao mudar critérios, volte à primeira página; mostre critérios ativos, removíveis individualmente, e uma opção de limpar.
- Mostre contagem apenas quando o total for confiável. Diferencie lista vazia de “nenhum resultado para estes critérios”. Em erro ou resultados parciais, explique a limitação e ofereça tentar novamente.
- Preserve busca e filtros ao paginar e, se o produto permitir, em URL e navegação voltar/avançar. A seleção deve ter escopo declarado: página atual ou todos os resultados correspondentes.

### Exclusão em lote e recuperação

Deixe explícito quantos clientes estão selecionados e a que conjunto pertencem. Antes de excluir, apresente um resumo com o escopo e uma ação nomeada, como “Excluir 12 clientes”. Use confirmação proporcional ao impacto; não dependa de uma animação ou toast breve para comunicar o resultado.

Cada tentativa deve distinguir estados que o serviço realmente consegue informar: em processamento, concluída, falha confirmada ou resultado desconhecido. Se houver timeout, não afirme que a exclusão falhou nem incentive a reenviar às cegas. Ofereça consultar o estado ou reconciliar com os dados atuais, se o serviço suportar isso. Só permita retry após verificar o resultado e as garantias de idempotência. Não prometa desfazer exclusões sem suporte real.

### Tela estreita, teclado e movimento

Em tela estreita, mantenha busca e resumo dos filtros acessíveis; filtros adicionais podem ficar num painel alcançável. Preserve os campos essenciais e a navegação entre páginas. Garanta que seleção e ações por linha ou em lote funcionem por toque, sem depender de hover.

Prefira uma tabela semântica se comparação entre atributos for central. Não use `role="grid"` sem necessidade de navegação por células com setas. Rotule cabeçalhos, ordenação, caixas de seleção e ações; mantenha foco visível e previsível, e anuncie mudanças de resultados e estados de exclusão de forma acessível.

Eu evitaria animar cada linha: em uma lista densa, atualizações frequentes podem atrapalhar comparação e foco. Atualize os resultados prontamente e comunique o estado em texto. Se alguma transição informar continuidade, mantenha-a breve, interrompível e respeite preferência por movimento reduzido; nenhuma informação essencial deve depender dela.

## Estados a cobrir

Inicial/carregando, resultados, sem resultados, filtros sem correspondência, carregamento parcial, erro de busca, sem permissão quando aplicável, seleção vazia, exclusão em andamento, sucesso confirmado, falha confirmada, resultado desconhecido e falha de reconciliação. Preserve consulta e filtros em erros recuperáveis.

## Verificações recomendadas

- Busca rápida com respostas fora de ordem, filtros combinados e mudança de página durante carregamento.
- Seleção na página versus todos os resultados, páginas com alterações concorrentes e ordenação com empates.
- Exclusão confirmada, falha confirmada, timeout com sucesso tardio, timeout com falha, submissão repetida e indisponibilidade da consulta de estado.
- Teclado completo, ordem e retorno do foco, leitores de tela, zoom/reflow, tela estreita, alvos de toque e movimento reduzido.
- Campos longos ou ausentes, contagem total incerta e recuperação de dados desatualizados.

## Desconhecidos

Não foram fornecidos campos pesquisáveis, semântica de correspondência, filtros disponíveis, garantias de ordenação, comportamento de seleção entre páginas, contrato de idempotência, mecanismo de consulta do resultado da exclusão, possibilidade de desfazer, permissões nem convenções visuais existentes. As recomendações sobre reconciliação e retry dependem dessas capacidades; devem ser confirmadas antes de definir o texto final e o fluxo.

Usei as referências de coleções e grades, busca e filtros, paginação, movimento e estados de interação. Não executei busca no grafo nem alterei arquivos.