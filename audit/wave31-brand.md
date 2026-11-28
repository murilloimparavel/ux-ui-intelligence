# Wave 31: revisão de checklists Brand Squad (8 arquivos)

## Escopo e base de comparação

Revisão documental dos oito arquivos do snapshot `brand-squad-sav`, sem editar fontes, skill ou inventário. Referências UXI consultadas: `skills/ux-ui-intelligence/SKILL.md`, `references/workflows/brand-to-interface.md`, `references/foundations/visual-ui.md` e `references/INDEX.md`. O critério é recomendar apenas melhorias que façam sentido para UX/UI de produto: traduzir decisões de marca aprovadas em interface verificável, preservar clareza, hierarquia, estados, acessibilidade e escopo. Esta leitura não confirma mérito estratégico, mercado, disponibilidade jurídica, métricas nem validação com usuários.

## Decisões por arquivo

### `checklists/ries/focus-and-category-audit.md`

**Evidência:** organiza foco, domínio e divisão de categoria, disciplina de portfólio, scoring percentual e aprovação por agentes. Perguntas como liderança, potencial de categoria, poda e sacrifício são julgamentos estratégicos, sem procedimento ou evidência operacional definidos.

**Decisão:** manter fora do escopo UXI; nenhuma mudança recomendada no checklist estratégico. Se um resultado aprovado for usado em produto, registrar a decisão como input aprovado ou hipótese, e identificar interfaces/touchpoints afetados. A UXI não deve inferir necessidade, hierarquia de tarefas ou capacidade do produto a partir da ambição de foco.

**Comparação:** a UXI trata posicionamento e identidade como insumos, distingue decisão aprovada de proposta e exige evidência antes de alegações sobre capacidade ou necessidade. O arquivo tem detalhe suficiente para tópicos de estratégia, mas não especifica mapeamento para interface; isso só seria pertinente em uma tarefa explícita de tradução da marca para produto.

### `checklists/ries/positioning-statement-audit.md`

**Evidência:** verifica espaço mental, palavra associada, concorrentes, sacrifícios, consistência e execução em comunicação/canais. Usa métricas de pontuação e validação por agentes, sem indicar como examinar telas, conteúdo transacional ou estados do produto.

**Decisão:** manter o foco estratégico. Melhoria UXI apenas quando houver uso do posicionamento em uma interface: acrescentar uma etapa de tradução que liste decisões aprovadas e propostas, superfícies e mensagens afetadas, e possíveis conflitos com clareza e tarefas existentes. Não converter “palavra própria” em rótulos ou vocabulário de produto sem evidência.

**Comparação:** `brand-to-interface` pede exemplos concretos de mensagens e mapeamento leve decisão de marca → papel/token/asset → componente e estado, com origem e status. O checklist descreve bem consistência de posicionamento em nível de marca, mas não detalha a aplicação digital que estaria fora do seu escopo atual.

### `checklists/screening-legal-preliminar.md`

**Evidência:** solicita buscas em INPI e bases estrangeiras, similaridade, direitos, domínio, redes sociais e regulação, e classifica o resultado por percentuais. Não registra método, data, jurisdição aplicável ou responsável técnico.

**Decisão:** fora do escopo UXI. Não avaliar nem endossar critérios legais, pontuação ou conclusão de disponibilidade. Para o trabalho de interface, tratar nome/ativos como decisões fornecidas por responsáveis competentes e ainda sujeitas ao status que esses responsáveis atribuírem; usar essa informação apenas como input de conteúdo/identidade. Não emitir conclusão jurídica.

**Comparação:** UXI não fornece rota para clearance de marca ou aconselhamento jurídico. `brand-to-interface` alerta que comparação e pesquisa não provam disponibilidade de trademark. Não cabe adicionar critérios legais ao método UXI.

### `checklists/sharp/distinctive-assets-audit.md`

**Evidência:** inventário sensorial, fama/unicidade, quadrantes, benchmarking, consistência, plano e periodicidade. Afirmações de reconhecimento e atribuição dependem de mensuração, mas o checklist não especifica instrumento, amostra ou proveniência. Quadrantes são aplicados como ações diretas.

**Decisão:** nenhuma alteração UXI necessária para a auditoria de ativos em si. Ao levar um ativo aprovado para UI, registrar sua origem/status, contexto de uso, papel e componente/estado; inspecionar combinações renderizadas, contraste, foco e variações de tema. Tratar alegações de fama, unicidade ou memorabilidade como dados fornecidos, não como resultado da revisão UXI.

**Comparação:** `brand-to-interface` dá um handoff conciso para tokens/ativos e exige status e fonte; `visual-ui` exige inspeção em conteúdo, superfícies e estados reais e não aceita preferência estética como prova de usabilidade. O texto do checklist é detalhado em estratégia de ativos e gestão, porém não cobre aplicação e acessibilidade em componentes digitais.

### `checklists/sharp/double-jeopardy-audit.md`

**Evidência:** lista métricas de penetração/lealdade, segmentação, investimento em alcance, share of voice e monitoramento, e conclui níveis com afirmações de crescimento conforme evidência científica. O arquivo não define fontes nem limita inferências causais do score.

**Decisão:** fora do escopo UXI; não avaliar a validade dos princípios, métricas, targeting ou recomendações de mídia. Em produto, qualquer implicação deve chegar como requisito/hipótese identificada; a interface ainda deve priorizar tarefa, compreensão, controle e recuperação, sem converter segmentação de marketing em personalização ou fluxo sem evidência específica.

**Comparação:** UXI orienta hierarquia e padrões pela tarefa real e explicita que princípios cognitivos geram perguntas testáveis, não prova de eficácia. Não há uma recomendação de UI genuína que justifique expandir este checklist de estratégia de crescimento.

### `checklists/sharp/mental-availability-audit.md`

**Evidência:** combina CEPs, ativos distintivos, alcance/frequência e métricas de mídia/memória. Inclui reconhecibilidade e associação como mensurações, mas não explica como os dados seriam obtidos nem diferencia evidência de inferência.

**Decisão:** manter como auditoria de marca/mídia. Para ativos efetivamente aplicados em interface, revisar se o reconhecimento não prejudica leitura, ordem visual, rótulos, foco ou compreensão da ação; verificar estados e tamanhos suportados. Isso é uma checagem de interface, não comprovação de disponibilidade mental ou lembrança.

**Comparação:** `visual-ui` limita o que se pode concluir da aparência e pede que cada distinção visual ajude a escanear, comparar, entender estado ou agir. `brand-to-interface` separa identidade aspiracional de necessidade e capacidade demonstrada. O checklist cobre exposição e memória em detalhe, mas não traz salvaguardas para tradução no produto.

### `checklists/sharp/physical-availability-audit.md`

**Evidência:** cobre distribuição, prateleira, formatos, preço, marketplaces, busca, compra online, logística e ruptura. A parte de e-commerce cita “experiência fluida” e fricção sem indicar tarefas, estados, critérios ou superfície; boa parte é comercial/logística.

**Decisão:** sem alteração no escopo de distribuição. A frase sobre compra online pode encaminhar para uma revisão UXI separada e delimitada do fluxo real: encontrar produto, entender variante/preço/disponibilidade, adicionar ao carrinho, checkout e recuperação de erro, conforme a interface existente. Não presumir que o checklist validou facilidade ou que a UXI avalia logística física.

**Comparação:** `INDEX.md` encaminha fluxos digitais para revisão de interface e componentes pertinentes; `visual-ui` pede checagem responsiva com conteúdo e estados reais; a skill exige distinguir observação, interpretação e proposta. O checklist é amplo em canal e operação, mas vago no único trecho que toca diretamente experiência digital.

### `checklists/sharp-distinctive-assets.md`

**Evidência:** pergunta por reconhecimento isolado, cores proprietárias, tagline, fama, atribuição, singularidade, uso consistente e guidelines, com faixas percentuais. “Reconhecido pela maioria”, “único” e “memorável” são alegações empíricas sem método explicitado. A consistência é descrita como universal em touchpoints.

**Decisão:** não alterar a auditoria de ativos. Ajuste de UXI apenas na aplicação digital: substituir uma exigência absoluta de consistência em todos os touchpoints por uso conforme o contexto e padrões existentes, documentando variações aprovadas; auditar ativo em tamanho e superfície reais, inclusive monocromia/light-dark quando aplicável, sem tratar reconhecimento como comprovado por inspeção. Em interfaces, a identidade deve coexistir com legibilidade, foco e estados acessíveis.

**Comparação:** `brand-to-interface` recomenda examinar aplicações em tamanhos e superfícies relevantes e verificar tokens/pares de cor renderizados; `visual-ui` orienta a hierarquia pelo propósito da superfície e adverte contra ruído decorativo. O checklist é conciso e abrange identidade, mas generaliza consistência e não contempla contraste/contexto, status da evidência ou impacto da expressão visual na tarefa.

## Síntese

As oportunidades genuínas são limitadas: os checklists têm escopo majoritariamente estratégico, comercial ou de mensuração de marca. A tradução para UI deve ocorrer como trabalho subsequente, com input aprovado claramente separado de hipótese, mapeamento proporcional para superfícies/componentes/estados e inspeção de conteúdo e combinações reais. Só `physical-availability-audit.md` nomeia explicitamente uma experiência online, mas sem delimitar tarefas; `distinctive-assets-audit.md` e `sharp-distinctive-assets.md` têm ligação direta com expressão visual, sem que isso autorize inferir reconhecimento ou usabilidade. Nenhum arquivo foi avaliado aqui quanto a validade legal, desempenho de mercado ou resposta de usuários.
