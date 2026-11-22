Comparei os casos com os IDs, títulos e definições da taxonomia. **Não consultei buscas nem resultados de ranking, e não alterei arquivos.** Não há IDs inválidos entre C01–C24: os dois IDs inválidos mencionados no método já foram substituídos por IDs válidos.

A taxonomia define relevância, mas não uma escala formal para separar nota 2 de 1. Por isso, marco como substantivas as notas que parecem contrariar diretamente o escopo do conceito ou da consulta. As demais são alternativas plausíveis, não erros certos. Não proponho mudanças no split: C01–C12 continuam em `development`; C13–C24, em `holdout`.

## Críticas substantivas

- **C02 — `UXI-DEC-CARDS-TABLE: 1` → considerar 2.** A pergunta pede qual comportamento de tabela ou grade considerar para comparar registros, selecionar linhas pelo teclado e fazer ações em lote. A decisão cards versus tabela se aplica diretamente à escolha entre representações. A nota 1 parece baixa para esse vínculo explícito.
- **C04 — `UXI-DEC-FORMS: 1` → considerar 2.** A decisão cobre controles, validação e recuperação; a consulta pergunta por padrões para um formulário longo com resumo de erros e foco nos campos inválidos. A relação é central, não apenas incidental.
- **C11 — `UXI-COMP-COLLAB: 1` → considerar 2.** A consulta diz que as preferências podem afetar toda a equipe. A definição do componente cobre trabalho compartilhado, visibilidade de estado e recuperação; esse impacto torna colaboração diretamente relevante para a decisão de salvar ou desfazer.
- **C14 — `UXI-PAT-DATA-TABLE: 1` → considerar 2.** A consulta descreve uma tabela de auditoria, seleção por teclado e uso por leitores de tela. O padrão de tabela semântica é explicitamente pertinente à estrutura acessível e à navegação de dados. A nota 1 subestima essa conexão.
- **C19 — `UXI-COMP-FORMS: 1` → considerar 0 ou remover como julgamento negativo.** A entrevista trata de como administradores concedem acesso temporário e de como converter respostas em requisitos. Isso não pede projetar controles ou configurar permissões na interface. A pertinência de formulários não está demonstrada pela consulta.
- **C24 — `UXI-FND-HUMAN: 1` → considerar 0 ou remover como julgamento negativo.** A consulta é metodológica: experimento controlado, métricas, amostra e randomização. A fundação de fatores humanos trata de metas, modelos mentais e contexto; não há indicação de que esses temas sejam necessários para responder à pergunta. O ID de pesquisa e validação já cobre o foco expresso.

## Alternativas plausíveis, sem correção obrigatória

- **C01 — `UXI-DEC-PAGING: 1`:** paginação está explícita, mas a pergunta também descreve o estado esperado ao avançar de página. Uma nota 2 é defensável; manter 1 também é defensável se a decisão entre paginação e rolagem contínua não for necessária.
- **C03 e C15 — `UXI-FND-INTERACTION: 1` em C03 e `: 2` em C15:** ambas envolvem estados e recuperação. C15 pergunta explicitamente quais estados revisar, o que justifica 2; C03 enfatiza colaboração e conflitos, então 1 é plausível.
- **C05 e C17 — `UXI-FND-SYSTEMS: 1`:** consistência de sistema visual pode apoiar ambas as tarefas, mas a taxonomia não torna governança de componentes central a uma pergunta sobre hierarquia ou layout de dashboard. Nota 1 é plausível.
- **C07 — `UXI-COMP-INPUTS: 1`:** o estudo analisa abandono na recuperação de senha, então controles de entrada podem ser contexto útil. A consulta, porém, pede estrutura de pesquisa e avaliação dos achados. Nota 1 é plausível.
- **C08 — `UXI-COMP-INPUTS: 1`:** campos são citados como parte dos padrões a definir; a relevância é contextual, enquanto governança e auditoria de componentes são centrais.
- **C09 — `UXI-PAT-NAVIGATION: 1`:** a equipe compara busca com navegação por categorias, mas o padrão de navegação do produto pode ser útil para concretizar a alternativa.
- **C10 — `UXI-PAT-DATA-GRID: 1`:** a pergunta pede tabela semântica e virtualização, não uma grade interativa. Ainda assim, a menção a milhares de registros e comparação torna o padrão uma alternativa contextual.
- **C12 — `UXI-COMP-FORMS: 1`:** a taxonomia inclui permissões e configurações nessa família, mas a pergunta não especifica um formulário. A relação indireta justifica nota baixa ou exclusão do julgamento.
- **C13 — `UXI-PAT-PAGINATION: 1` e `UXI-COMP-FEEDBACK: 1`:** há total de resultados e estados vazios, mas paginação e feedback são apenas possíveis partes da solução; o texto não especifica paginação nem um padrão particular de mensagem.
- **C17 — `UXI-DEC-CHART: 1`:** a pergunta pede considerações sobre gráficos, sem perguntar qual gráfico escolher. A decisão pode ajudar, mas é plausivelmente contextual.
- **C18 — `UXI-COMP-FEEDBACK: 1`:** a mensagem de status está na consulta; feedback é pertinente ao sucesso, embora o foco principal seja movimento reduzido.
- **C19 — `UXI-FND-COLLAB: 1`:** conceder acesso envolve pessoas e coordenação, mas a entrevista não trata de handoff, colaboração de design/engenharia ou ownership. Uma nota 0 é plausível.
- **C20 — `UXI-FND-HUMAN: 1`:** fatores humanos podem orientar a avaliação do custo cognitivo, embora a decisão explícita sobre filtros esteja mais diretamente coberta pelos padrões de filtro.
- **C22 — `UXI-DEC-SAVE: 1`:** revisar e reverter a mudança torna salvar/desfazer pertinente. A consulta, porém, centra-se em explicar o impacto de permissões, então 1 é plausível.
- **C23 — `UXI-COMP-COLLAB: 2`:** a caixa de entrada é compartilhada, o que sustenta colaboração; nota 1 também seria razoável se “compartilhada” significar apenas uma fila comum, sem edição concorrente ou resolução de conflitos.

## Ambiguidade das consultas

- **C02:** “table or grid behavior” pode significar comparar alternativas de representação ou escolher uma grade interativa com foco gerenciado. A consulta menciona seleção por teclado, mas não esclarece se os usuários editam células ou navegam célula a célula. Isso deixa incerta a fronteira entre tabela semântica e data grid.
- **C05 e C17:** “analytics page/dashboard” pode pedir tanto hierarquia e composição visual quanto decisões sobre visualização de dados. Em C17, “chart considerations” é especialmente aberto: pode significar encodings, legibilidade ao ar livre ou responsividade.
- **C07:** “evaluate the findings” pode referir-se à análise dos dados de pesquisa ou à avaliação da usabilidade do fluxo de recuperação. O restante da consulta favorece pesquisa e validação, mas o objeto da avaliação poderia ser mais explícito.
- **C11 e C22:** “preferências” e “organization-wide permission” diferem em escopo e consequência. Em ambos, não fica claro se desfazer é uma capacidade de produto necessária ou apenas uma opção a comparar, o que afeta a força de `UXI-DEC-SAVE`.
- **C13:** “sem perder a posição” pode significar preservar a página atual, a rolagem, ou a posição do foco após atualização. “Número total de resultados” também não diz se a coleção usa paginação. A consulta não determina com clareza a relevância de paginação.
- **C14:** “selecionar linhas e colunas” pode descrever seleção de células em uma grade interativa ou seleção de itens em uma tabela com controles separados. Especificar se há navegação de foco entre células ajudaria a distinguir os padrões.
- **C15:** “deciding whose version to keep” pode significar resolução de conflito colaborativo, ou um fluxo de revisão/aprovação com decisão humana. O contexto de coautoria favorece a primeira interpretação, mas não a fecha.
- **C19:** a consulta combina técnica de entrevista e transformação de respostas em requisitos, sem indicar se a pesquisa é sobre o processo de acesso, a interface administrativa ou políticas organizacionais. Essa falta de foco contribui para a incerteza dos julgamentos de colaboração e formulários.
- **C20:** “filters caros” pode significar custo computacional, latência, custo de negócio ou esforço para avaliar combinações. O motivo para um botão “Aplicar” muda conforme a interpretação.
- **C23:** “ações que podem ser desfeitas” não esclarece se desfazer é uma capacidade já decidida a desenhar ou uma opção em aberto. Isso torna a nota para feedback e confirmação dependente da interpretação.
- **C24:** a consulta pede avaliar amostra e randomização, mas não especifica unidade de randomização, métrica primária nem risco de contaminação. Isso não invalida os IDs metodológicos julgados como 2, mas limita o que a consulta permite avaliar.

Os demais casos têm escopo suficientemente explícito para os julgamentos apresentados.