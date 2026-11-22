## Recomendação

Trate isso como uma interface de operação sobre um conjunto grande e mutável. Mantenha busca, filtros e paginação no servidor; deixe claro o que está carregado, selecionado e pendente. Não presuma que a lista exibida contém todos os clientes.

### Comportamento e escolhas

- **Busca ao digitar:** aplique um pequeno atraso antes de consultar o servidor e ofereça uma ação explícita para limpar a busca. Cada consulta deve ter uma identidade ou versão; descarte respostas antigas se chegarem depois de uma consulta mais recente. Indique quando a lista está atualizando.
- **Filtros:** mostre os filtros ativos e permita removê-los individualmente ou limpar todos. Busca e filtros devem permanecer visíveis ou acessíveis ao mudar de página.
- **Paginação:** informe a página atual e a quantidade de resultados, se o servidor fornecer esses dados. Preserve busca e filtros ao paginar. Evite carregar todos os 200 mil clientes no navegador.
- **Seleção em lote:** diferencie “selecionar esta página” de “selecionar todos os resultados”. Selecionar todos os resultados filtrados exige suporte explícito do servidor, pois a seleção pode incluir registros que não estão na página carregada. Mostre o total selecionado e como desfazer a seleção. Ao mudar busca ou filtros, defina e comunique se a seleção será mantida ou limpa; a opção mais segura é limpá-la e explicar isso.
- **Exclusão:** antes de confirmar, mostre quantos clientes serão afetados e o escopo da seleção. Para ações em lote, ofereça uma confirmação clara, sem depender de um gesto difícil de reverter. Não apresente uma exclusão como concluída até receber confirmação confiável do servidor.

### Estados e recuperação

Inclua estados distintos para carregamento inicial, atualização, resultados, lista vazia, nenhum resultado para os critérios atuais, erro de busca ou filtro e erro de paginação. Em erros recuperáveis, preserve os critérios e a seleção quando for seguro e ofereça tentar novamente.

Para exclusões, represente cada operação com um identificador e estado próprio, como **em andamento**, **confirmada**, **falhou** ou **resultado desconhecido**. Um timeout não prova que a exclusão falhou: não repita automaticamente a operação sem garantias de idempotência, pois isso pode duplicar efeitos ou gerar uma situação ambígua. Consulte o estado da operação ou atualize os dados no servidor; se isso não for possível, informe que o resultado ainda não foi confirmado e ofereça uma verificação segura. Se houver falhas parciais, informe quantos itens foram excluídos e quantos precisam de atenção, quando essa informação estiver disponível.

Como respostas podem chegar fora de ordem, aplique a mesma proteção a busca, filtros, paginação e status de exclusão: respostas antigas não devem sobrescrever estado mais recente. Após excluir, atualize a lista a partir do servidor e ajuste seleção e paginação conforme os resultados confirmados.

### Tela estreita, teclado e animação

Em tela estreita, prefira uma lista ou cartões com os campos essenciais, ações acessíveis por item e controles de seleção claros. Mantenha busca, filtros, seleção e paginação utilizáveis sem rolagem horizontal; detalhes secundários podem ser recolhidos, desde que continuem descobríveis.

Garanta navegação por teclado, foco visível, ordem de tabulação coerente, rótulos para controles e nomes acessíveis que identifiquem cada linha. Ao abrir ou fechar confirmação, mover o foco de forma previsível; após exclusão confirmada, não deixe o foco apontando para um elemento removido. Anuncie mudanças relevantes, como quantidade de resultados, conclusão, falha ou resultado desconhecido, em uma região apropriada para leitores de tela, sem anunciar cada atualização de forma excessiva.

Não anime cada linha. Movimento frequente em uma lista grande pode distrair, piorar a percepção de atualização e ser dispendioso. Prefira mudanças estáticas ou transições discretas para ações pontuais; respeite a preferência do sistema por movimento reduzido e nunca use animação como único indicador de estado.

### Verificações recomendadas

- Respostas de busca e filtros fora de ordem não substituem resultados mais recentes.
- Paginação preserva os critérios e não duplica ou perde seleção sem aviso.
- “Selecionar página” e “selecionar resultados” têm escopos inequívocos.
- Timeout de exclusão mantém o estado como desconhecido até uma verificação confiável.
- Exclusão parcial, falha e atualização da lista são comunicadas corretamente.
- Fluxo completo é operável só por teclado, com foco visível e anúncios acessíveis.
- Busca, filtros, seleção, confirmação e paginação funcionam em tela estreita.
- Movimento reduzido é respeitado.

## Desconhecidos

Não foram informados os campos disponíveis, a semântica dos filtros, se o servidor oferece seleção global, exclusão idempotente, identificador ou consulta de status da operação, nem quais garantias de consistência ou contagem ele fornece. Essas capacidades determinam quais opções de seleção, confirmação e recuperação podem ser implementadas com segurança.