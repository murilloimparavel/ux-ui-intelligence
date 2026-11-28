# Wave 32: revisão de checklists Brand Squad (8 arquivos)

## Escopo e base de comparação

Revisão documental dos oito arquivos do snapshot `brand-squad-sav`, sem editar fontes ou skill. Referências UXI consultadas: `skills/ux-ui-intelligence/SKILL.md`, `references/workflows/brand-to-interface.md`, `references/foundations/visual-ui.md`, `references/foundations/evaluation-and-validation.md` e `references/foundations/research-and-validation.md`. O recorte é somente o que pode informar trabalho UX/UI de produto: aplicação de decisões aprovadas em superfícies digitais, conteúdo, componentes, estados e avaliação de tarefas. Não validei afirmações de mercado, usuário, ciência, métricas, recall, validade legal, cultura organizacional ou eficácia comercial.

## Decisões por arquivo

### `checklists/sharp-laws-growth-check.md`

**Evidência:** itens 8-18 tratam de penetração, frequência, retenção, compradores ocasionais, alcance de mídia, disponibilidade mental/física e equilíbrio entre branding e ativação. O scoring de itens 24-29 resume aderência estratégica em percentuais.

**Decisão:** manter fora do escopo UXI, sem adição ao checklist de crescimento. Se uma implicação aprovada orientar uma interface ou fluxo, tratá-la como requisito ou hipótese de produto, identificar as superfícies afetadas e revisar a tarefa, compreensão, controle e estados reais. Não traduzir prioridade de alcance em targeting, personalização ou mudança de fluxo sem evidência própria.

**Comparação:** o checklist fonte é mais específico sobre os conceitos de crescimento, mas não descreve decisões de interface. A UXI é melhor para a etapa posterior: `SKILL.md` pede que princípios gerem perguntas testáveis, e `brand-to-interface` separa identidade/ambição de necessidade e capacidade comprovadas. Nenhuma adição de UXI ao checklist de estratégia é indicada.

### `checklists/sharp-mental-availability.md`

**Evidência:** itens 8-19 verificam CEPs, associação e frescor de memória, consistência de comunicação, ativos como atalhos mentais, identificação em baixa atenção e métricas como top-of-mind e associação espontânea. Há scoring percentual nos itens 25-30.

**Decisão:** manter as verificações de memória e mídia no escopo de marca. Somente se ativos forem aplicados em UI, recomendar inspeção da hierarquia e da identificação em superfícies e estados reais, confirmando que o ativo não prejudica leitura, rótulos, foco, entendimento da ação ou contraste. A inspeção UXI não atesta reconhecimento nem disponibilidade mental.

**Comparação:** a fonte detalha melhor o planejamento de CEPs e mensuração de marca. `visual-ui` e `brand-to-interface` são melhores para verificar a expressão visual efetivamente renderizada e seu efeito na tarefa, e distinguem preferência visual de evidência de usabilidade. Não recomendo transplantar métricas de marca para UXI.

### `checklists/sharp-physical-availability.md`

**Evidência:** itens 8-19 incluem cobertura de canais, e-commerce/marketplaces/apps de delivery, visibilidade na página/plataforma, processo de compra “sem fricção”, formatos, preço, cobertura geográfica, rupturas e indicadores de distribuição/share of shelf.

**Decisão:** preservar distribuição, preço, sortimento e ruptura como critérios comerciais. Para a experiência em e-commerce explicitamente citada nos itens 10-14, a única adição de escopo UXI recomendada é delimitar uma revisão separada do fluxo real: localizar o produto, entender variante/preço/disponibilidade, adicioná-lo ao carrinho, concluir compra e recuperar-se de erros, conforme aplicável. Não inferir facilidade a partir da presença do canal nem avaliar logística física.

**Comparação:** o arquivo é mais amplo em disponibilidade física e comercial. A UXI dá detalhe superior para o trecho digital: `evaluation-and-validation` define revisão por tarefa, estados e recuperação; `visual-ui` pede conteúdo real e responsividade. O critério de “sem fricção” é vago em relação a essa orientação e poderia encaminhar para revisão UXI específica, sem expandir a checklist de distribuição.

### `checklists/sharp-reach-targeting.md`

**Evidência:** itens 8-19 recomendam penetração, alcance amplo, não restringir público, incluir compradores atuais e potenciais/light buyers, justificar segmentação, priorizar reach sobre frequência, escalar mensagem e medir alcance/penetração.

**Decisão:** fora do escopo UXI, sem mudança no checklist de targeting ou de mídia. Caso uma decisão de audiência resulte em variação de conteúdo ou interface, avaliar essa variação na tarefa de produto pertinente e declarar como hipótese até haver evidência. A UXI não deve decidir o tamanho do mercado nem transformar alcance amplo em experiência uniforme por padrão.

**Comparação:** a fonte é mais detalhada sobre estratégia de mídia; a UXI é melhor para avaliar clareza e acessibilidade de uma mensagem dentro de uma interface e para não confundir premissa com evidência. A regra de UXI se aplica à execução, não como crítica aos critérios de alcance.

### `checklists/smile-scratch-rapido.md`

**Evidência:** itens 8-19 avaliam se um nome é sugestivo, significativo, evocativo, extensível e emocional, além de escrita, semelhança, restrição futura, irritação, genericidade, conhecimento interno e pronúncia. O score dos itens 25-30 é percentual.

**Decisão:** naming estratégico permanece fora do escopo UXI. Se um nome aprovado aparecer como rótulo, nome de recurso, categoria ou conteúdo de interface, recomendar verificação contextual de compreensão, distinção e pronúncia quando aplicável; não adotar a avaliação de personalidade, extensibilidade ou conflito entre marcas como critério UXI. Para dúvida de compreensão, usar tarefa/teste adequado e reportar método e limites, não pontuação intuitiva.

**Comparação:** SMILE/SCRATCH tem cobertura mais ampla do processo de naming. UXI oferece critérios melhores somente para os usos concretos em interface: `research-and-validation` recomenda tarefa neutra e observação de compreensão, e `brand-to-interface` preserva clareza de rótulos e conteúdo. Nenhuma extensão necessária ao checklist geral de nomes.

### `checklists/success-audit-completo.md`

**Evidência:** itens 8-19 combinam metas de marca, awareness, percepção, diferenciação, consistência entre touchpoints, engajamento, métricas de negócio/ROI, comunidade, aprendizados, evolução e governança. Usa scoring percentual nos itens 25-30.

**Decisão:** não incorporar resultados de marca ou negócio como critérios UXI. A oportunidade limitada é que, ao auditar touchpoints digitais, a consistência seja interpretada junto ao contexto e às tarefas: conferir decisões de marca aprovadas, variações permitidas, conteúdo, componentes e estados, registrando incompatibilidades concretas em vez de exigir uniformidade abstrata. Medir resultado de interface com critérios de tarefa e evidência apropriados, sem atribuir causalidade ou ROI de marca a uma inspeção UXI.

**Comparação:** o arquivo fonte reúne mais domínios de sucesso e governança, embora não detalhe métodos de avaliação. `brand-to-interface` é melhor na tradução e na checagem de contradições por aplicação; `evaluation-and-validation` é melhor em evidência, limitações e critérios de sucesso de UX. O score percentual do source não substitui esses métodos.

### `checklists/tagline-quality.md`

**Evidência:** itens 10-13 estabelecem limite de palavras, recall de 60% após exposição única, ritmo e reação emocional. Itens 16-25 cobrem alinhamento, benefício, diferenciação, permanência/campanha, meios, complemento ao nome, tradução e teste com público real. Itens 28-30 cobrem conflito de marca registrada, aprovação e lançamento; score e responsáveis aparecem nos itens 32-40.

**Decisão:** manter viabilidade jurídica, recall-alvo, aprovação e lançamento fora de UXI. Para tagline efetivamente usada em UI, adicionar somente como etapa de tradução: preservar a mensagem aprovada sem competir com rótulos, instruções ou ação; verificar legibilidade, contexto e comportamento responsivo nos estados/superfícies em que aparece. Se a decisão depender de compreensão ou interpretação, definir tarefa e critério de sucesso antes da pesquisa, sem assumir que a meta de recall do source seja uma medida UXI válida.

**Comparação:** o source é mais abrangente em avaliação estratégica e de campanha. `brand-to-interface` detalha melhor a adaptação de voz para mensagens reais, com clareza e controle prioritários; `visual-ui` é melhor para conferir hierarquia no contexto renderizado. A indicação genérica “testada com público real” não especifica método, mas UXI não deve reescrever o processo de tagline fora de um pedido de produto.

### `checklists/teste-coerencia-interna-externa.md`

**Evidência:** itens 8-17 avaliam valores vividos, cultura, experiência do colaborador, liderança, comunicação interna, processos, contratação, treinamento, feedback e gaps internos/externos. O score dos itens 23-28 classifica a coerência em percentuais.

**Decisão:** conteúdo organizacional permanece fora do escopo UXI. Se a marca aprovada for aplicada a ferramentas internas ou comunicação digital para colaboradores, cabe revisar a interface e os conteúdos concretos para clareza, acessibilidade, tarefa e estados, identificando conflitos observáveis entre promessa e experiência. UXI não pode concluir que valores são vividos, cultura é coerente ou colaboradores estão alinhados com base em telas ou checklist.

**Comparação:** o source cobre fatores de cultura e gestão que UXI não avalia. `brand-to-interface` é melhor apenas para a ponte entre identidade aprovada e interface, enquanto `evaluation-and-validation` exige separar observação e interpretação e não atribuir conclusões mais amplas que a evidência. Sem essa aplicação a um produto interno, nenhuma adição é indicada.

## Síntese

Cinco arquivos são essencialmente de crescimento, targeting, naming ou cultura e ficam fora do escopo UXI. As oportunidades concretas de interface são estreitas: fluxo digital no checklist de disponibilidade física, ativos visuais no de disponibilidade mental, touchpoints digitais na auditoria de sucesso e conteúdo de tagline/nome quando usado em produto. Em todos, UXI acrescenta valor ao traduzir decisões aprovadas para componentes, estados e tarefas observáveis, sem validar alegações de marca, mercado ou negócio. Nenhuma edição aos checklists fonte foi feita.
