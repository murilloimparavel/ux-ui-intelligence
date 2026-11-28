# Wave 29 design-squad-sav review

Escopo: oito arquivos do snapshot `work/aiox-source/squads-filtered/design-squad-sav/`. Comparação documental com a skill UXI atual. Nenhum exemplo foi executado, e este relatório não declara validação visual ou de acessibilidade.

Referências UXI centrais: `references/workflows/design-system.md` (inventário, tokens, contratos, validação e governança); `references/foundations/visual-systems-and-engineering.md` (limites do sistema e tokens); `references/foundations/evaluation-and-validation.md` (métodos e limites de avaliação); `references/foundations/motion-design.md` (movimento e reduced motion); `references/foundations/visual-ui.md` (tema, estados, responsividade e hierarquia).

## Avaliação por arquivo

### 1. `lib/taxonomies/token-taxonomy.md`

**Evidência no snapshot:** “Global / Alias / Component” em três camadas; regras de kebab-case, máximo de quatro segmentos e uso de todos os tokens em temas light/dark; ciclo inclui remoção após “1 release cycle”.

**Comparação:** UXI já recomenda separar primitivos, papéis semânticos e decisões específicas de componente, mas expressamente como opção orientada à necessidade; pede cadeias curtas e rastreáveis, papel, fonte/valor, tema/plataforma, consumidores, ciclo de vida e migração (`design-system.md`, seções 5 e 8; `visual-systems-and-engineering.md`). UXI é melhor no enquadramento: não transforma uma nomenclatura, esquema de camadas, formato JSON, cobertura de temas ou prazo de remoção em norma universal.

**Decisão:** Não incorporar taxonomia nem regras fixas. **Adição útil:** nenhuma; os elementos positivos já estão cobertos com flexibilidade maior.

### 2. `lib/utilities/a11y-compliance-rubric.md`

**Evidência no snapshot:** checklist por quatro princípios WCAG, pesos qualitativos, mistura de automação e revisão manual; pontuação pass/partial/fail e faixas percentuais, com 85% como gate de produção. Também apresenta 24×24 como mínimo geral, recomendações de leitor de tela e ferramentas.

**Comparação:** UXI já distingue checagens automatizadas, inspeção manual, teclado/foco, tecnologia assistiva e critérios WCAG aplicáveis, e avisa que scan automático/APG não provam conformidade (`design-system.md`, seções 6 e 9; `evaluation-and-validation.md`). É mais correta em não inferir conformidade por média ou nota; alerta que checklists podem misturar versões e critérios de target size (`design-system.md`, seção 10). O rubric pode servir de lista inicial, mas seus pesos, score/gate e alguns “checks” omitem contexto, exceções e critério normativo.

**Decisão:** Não adicionar scores, pesos ou limite de release. **Adição útil:** nenhuma, pois os métodos e limites já estão explicitados na skill sem aparentar certificação agregada.

### 3. `lib/utilities/animation-tokens-map.md`

**Evidência no snapshot:** catálogo de seis durações (0–800 ms), easings, exemplos CSS, pulse/spinner/stagger; reduz toda animação/transição a 0 ms em `prefers-reduced-motion`; recomenda animar apenas transform/opacity para 60fps e evitar propriedades de layout.

**Comparação:** `motion-design.md` já recomenda partir dos tokens existentes, tratar duração/easing como variáveis dependentes de distância, tamanho, modalidade, frequência e preferência; não universaliza tempos nem presume que transform/opacity sempre vence sem perfil. Também diferencia redução de motion essencial e não essencial, controle/interruptibilidade, estados, conteúdo legível sem animação e limites WCAG. A UXI é mais segura e completa do que esses valores e exemplos genéricos.

**Decisão:** Não incorporar mapa de valores nem CSS. **Adição útil:** nenhuma. O arquivo acrescenta receitas, não regra conceitual ausente.

### 4. `lib/utilities/breakpoint-map.md`

**Evidência no snapshot:** seis faixas fixas de largura, colunas/margens/gutters e layouts prescritos por classe de viewport (por exemplo, navegação, tabelas e modais); recomenda mobile-first e container queries.

**Comparação:** UXI já indica breakpoints conforme relevância, preservação de informação/ações, adaptações por tarefa e inspeção em tamanhos representativos. Pede 320 CSS px quando aplicável, zoom 200%, RTL, conteúdo longo/localizado, forced colors e orientação (`visual-ui.md`). É superior ao mapa porque não trata largura como sinônimo de dispositivo, nem fixa navegação ou apresentação sem contexto. A preferência por container queries é uma decisão de implementação que requer evidência no produto.

**Decisão:** Não incorporar faixas ou layout table. **Adição útil:** nenhuma; preservar checagens de reflow e comportamento contextual já presentes.

### 5. `lib/utilities/color-roles.md`

**Evidência no snapshot:** papéis para surface/text/action/feedback/border em light/dark, valores de paleta exemplares, razões de contraste e instrução para nunca consumir cores primitivas diretamente.

**Comparação:** UXI já cita text, surface, border, focus e status como exemplos de papel semântico, exige origem/valor, escopo de tema/plataforma e verificação de estados reais; pede verificar combinações representativas e não copiar mapeamentos ausentes (`design-system.md`, seção 5). `visual-ui.md` também exige contraste e sentido em foco, disabled, erro, seleção e tema escuro, sem depender apenas de matiz. A skill é melhor por não afirmar que uma tabela de papéis ou cores é universal; os números do snapshot também não substituem a aplicação do critério WCAG correto à combinação específica.

**Decisão:** Não importar paleta nem esquema fechado. **Adição útil:** nenhuma; coberto com contexto e procedimento de validação mais fortes.

### 6. `lib/utilities/design-quality-rubric.md`

**Evidência no snapshot:** seis dimensões com pesos que somam 100%, descritores de score 1–5 e classificação composta; “Gold Standard” e “Production Ready” em faixas numéricas, com mínimo 3,5 para produção.

**Comparação:** UXI oferece revisão baseada em observações, impacto, evidência, confiança, risco e verificações proporcionais; não atribui qualidade de experiência por uma média de aderência a tokens ou aparência. O workflow de design system diz explicitamente para tratar checklists upstream como prompts, não scores pass/fail, e rejeita metas fixas como prova de qualidade (`design-system.md`, seções 9–10). A skill é claramente melhor: os pesos mascaram trade-offs e a nota agregada pode rotular um design sem validação correspondente.

**Decisão:** Não incorporar rubric/score. **Adição útil:** nenhuma.

### 7. `lib/utilities/elevation-scale.md`

**Evidência no snapshot:** seis níveis shadow com offsets/opacidades e exemplos de usos; associa níveis a modais, tooltips, cards e hover; sugere no máximo três níveis visíveis e fallback de dark mode com brilho/borda.

**Comparação:** UXI contempla elevação/bordas como família relevante, mas não define escala numérica universal (`design-system.md`, seção 3). `visual-systems-and-engineering.md` e `visual-ui.md` pedem tokens segundo convenções existentes e revisão renderizada de temas/estados, observando que sombras, bordas e superfícies mudam de percepção em dark mode. A escala fixa de snapshot é uma possível referência de implementação, mas os papéis atribuídos (ex.: tooltip vs modal) variam por plataforma e produto.

**Decisão:** Não incorporar números, z-index ou quantidade máxima. **Adição útil:** nenhuma; a abordagem atual já instrui a validar o efeito em contexto.

### 8. `lib/utilities/spacing-scale.md`

**Evidência no snapshot:** escala nomeada a partir de base 4px, com valores de 1 a 96px; regras por tamanho de componente e breakpoint; checklist proíbe valores arbitrários e determina pelo menos 8px entre alvos.

**Comparação:** UXI já trata spacing/layout e density como fundações a considerar quando justificadas; recomenda consistência sem exigir tokenização de valores isolados (`design-system.md`, seções 3 e 5; `visual-systems-and-engineering.md`). `visual-ui.md` associa espaçamento a agrupamento e hierarquia, mas adverte que densidade depende da tarefa e que texto, controles e conteúdo não devem ser comprimidos/deletados por uma regra estética. A escala exata e “+1/+2 steps” são convenções locais, não regras transferíveis. A regra de 8px entre alvos não deve ser tomada como requisito WCAG geral.

**Decisão:** Não incorporar escala ou ajustes por viewport. **Adição útil:** nenhuma; a skill já cobre uso contextual e evita tamanhos mágicos sem evidência.

## Síntese

Nenhum dos oito arquivos justifica adição à skill atual. Há listas e valores que poderiam ajudar um time a iniciar um sistema concreto, mas o pedido desta comparação é a skill geral: ela já cobre os temas e acrescenta cautelas que faltam ao snapshot, especialmente sobre escopo, critérios WCAG aplicáveis, dependência de contexto, evidência de implementação e limites de pontuação. As recomendações de não incorporação referem-se à skill geral; um produto específico pode definir tokens ou metas próprias após observar suas plataformas, consumidores e critérios.
