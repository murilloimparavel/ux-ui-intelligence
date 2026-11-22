## Cenário 1: 200 clientes já carregados

**Recomendação:** um campo de busca na lista que filtre enquanto a pessoa digita, no conjunto completo dos 200 clientes. Para esse volume, a filtragem local é simples e evita uma espera por cada tecla. Defina quais campos são pesquisáveis e como tratar maiúsculas, acentos e correspondências parciais; não prometa tolerância a erros de digitação sem implementá-la.

Mostre o escopo da busca e ofereça uma forma clara de limpar o campo. Quando não houver correspondências, mantenha o termo digitado e permita editá-lo. Informe a contagem de resultados se ela for confiável.

**Verificação:** percorra os estados de lista inicial, termo digitado, resultados, busca sem correspondências e campo limpo. Com teclado, verifique acesso ao campo, foco visível e uso da ação de limpar. Confirme rótulo acessível e anúncio das atualizações de resultados para leitor de tela quando apropriado. Confira contraste, zoom e reflow; não dependa apenas de cor ou movimento para comunicar mudanças.

## Cenário 2: 200 mil clientes, paginação no servidor

**Recomendação:** faça busca e filtros no servidor, abrangendo o conjunto autorizado inteiro. Mantenha critérios aplicados visíveis e removíveis, sincronize-os com a URL para permitir atualização e navegação voltar/avançar, e reinicie a página quando os critérios mudarem. Aplique debounce calibrado à latência medida; cancele requisições antigas quando possível e ignore respostas atrasadas que não correspondam à consulta atual. Use ordenação determinística com um identificador único como desempate. Preserve os filtros ao navegar e atualizar.

Mostre que a busca está carregando sem bloquear a edição do campo. Em erro, indique que os resultados podem estar incompletos e ofereça nova tentativa. Para zero resultados, preserve os critérios e permita editá-los ou limpá-los. Não apresente resultados da página atual como se fossem todo o conjunto.

**Verificação:** simule respostas fora de ordem e confirme que uma resposta antiga nunca substitui a da consulta mais recente. Teste paginação após mudar filtros, atualização da página, voltar/avançar, erro e nova tentativa, além de ordenação estável. Verifique navegação por teclado, foco visível e não encoberto, rótulos e estados acessíveis, anúncio de carregamento e contagem, contraste e reflow. Meça latência p95, requisições redundantes ou substituídas, erros e abandono com instrumentação confiável e apropriada à privacidade.

## Cenário 3: teste A/B com 2% após um dia

**Não dá para concluir só com “2%” e “um dia” que o teste pode terminar.** Se 2% é a fração de tráfego alocada, esse dado não informa se há amostra e poder suficientes para detectar o efeito relevante. Se é a diferença observada entre variantes, ela também não basta: é preciso avaliar incerteza e importância prática.

Antes de decidir, confira o plano e a regra de parada definidos antes do lançamento, o tamanho de amostra estimado, a janela necessária para cobrir ciclos relevantes, a integridade da instrumentação e o equilíbrio da randomização, incluindo possível sample-ratio mismatch. Considere o desfecho principal e as métricas de proteção; evite encerrar porque um resultado momentâneo parece favorável. Se esses critérios ainda não foram definidos ou atendidos, o resultado de um dia é inconclusivo. Para entender por que pessoas têm dificuldade, complemente o experimento com observação de tarefas, pois o A/B pode estimar efeito, mas geralmente não explica o mecanismo.

**Base consultada:** `skills/ux-ui-intelligence/SKILL.md` e as referências sobre busca e filtros, estados de interação, avaliação e validação, e pesquisa. As recomendações são propostas derivadas do cenário; não inspecionei um sistema real nem observei usuários.