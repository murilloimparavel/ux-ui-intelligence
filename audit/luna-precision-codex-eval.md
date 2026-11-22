## Cenário 1: suporte compara clientes e executa ações em lote

**Recomendação:** use uma **tabela semântica** como ponto de partida. Colunas favorecem comparação de atributos repetidos. Se a equipe precisa mover o foco entre células com setas, selecionar por intervalos ou editar valores como em uma planilha, avalie um **grid interativo**. Ele exige regras mais complexas de foco e teclado; não basta adicionar `role="grid"` a uma tabela.

**Comportamento e acessibilidade**

- Defina se a seleção cobre a página visível, a consulta atual ou todos os resultados. Mostre esse escopo junto ao controle de ação em lote.
- Mantenha cabeçalhos associados às células, exponha ordenação e direção programaticamente e dê nomes claros aos controles por linha.
- No grid, documente e implemente navegação, entrada e saída do componente, seleção e interação com controles dentro das células. Evite conflitos entre setas de navegação e setas usadas por editores.
- Preserve foco e seleção após atualizar resultados ou executar ações. Inclua estados de carregamento, erro, sucesso parcial e falta de permissão.

**Confirmação e reversão**

Prefira desfazer quando a ação puder ser revertida com segurança e o sistema puder cumprir essa promessa. Para ações irreversíveis ou de alto impacto em muitos registros, mostre uma confirmação que identifique a ação, a consequência e o escopo selecionado. Informe o resultado por registro quando houver falhas parciais; não dependa apenas de uma notificação breve.

**Validação proposta:** teste com tarefas representativas de comparação, seleção por teclado e execução em lote. Verifique foco, leitor de tela, ampliação e reflow, seleção entre páginas, ordenação com valores empatados, falhas parciais e recuperação. A quantidade de registros, densidade real de colunas e ações disponíveis ainda precisam ser conhecidas para decidir se o grid traz benefício suficiente.

## Cenário 2: por que clientes abandonam a recuperação de senha?

**Recomendação:** comece com um estudo formativo de usabilidade moderado, baseado em tarefas, com pessoas que tentaram recuperar a própria conta ou que enfrentam as restrições relevantes. Observe o fluxo atual e peça que expliquem o que esperavam em pontos de hesitação, sem sugerir onde clicar. Registre sucesso, erros, pedidos de ajuda, abandono observado e recuperação após erro.

Se a equipe também precisa descobrir **com que frequência** ocorre cada problema, complemente com análise do funil existente, após verificar eventos, cobertura e privacidade. A observação moderada pode revelar mecanismos e dúvidas, mas uma amostra qualitativa pequena não estima prevalência nem prova causalidade. Entrevistas retrospectivas isoladas também podem não explicar o que ocorreu na tela.

As incertezas centrais são: onde os clientes abandonam, quais dispositivos e métodos de recuperação usam, se os eventos estão instrumentados e quais restrições de segurança ou suporte afetam o fluxo. Sem esses dados, não é possível atribuir uma causa específica. O primeiro estudo deve identificar barreiras plausíveis e orientar o próximo passo; não precisa começar com A/B.