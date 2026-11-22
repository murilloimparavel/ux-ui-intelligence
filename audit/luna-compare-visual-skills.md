# Auditoria somente leitura

**Método:** li a skill local e consultei metadados e arquivos públicos dos três projetos com `gh api`. Não clonei nem instalei nada, não executei conteúdo remoto e não alterei arquivos. A comparação considera os arquivos disponíveis na branch `main` e as releases consultadas; conteúdo e números publicados pelos próprios projetos não foram verificados de forma independente.

## Resumo

A skill local já cobre boa parte do núcleo de UX: contexto e evidência, estados, acessibilidade, decisões de interação, pesquisa proporcional ao risco e validação. As oportunidades mais claras são **rotas mais explícitas para trabalho visual e construção de sistemas de design**, além de **auditorias técnicas pontuais ligadas à implementação**.

Recomendo incorporar ideias de forma seletiva, especialmente separação entre crítica de design e auditoria técnica e documentação do sistema visual existente. Eu rejeitaria regras universais de estética, layout, imagens, movimento ou pontuação: os repositórios mostram abordagens úteis para seus próprios contextos, mas isso não demonstra que sirvam a todos os produtos.

## `nextlevelbuilder/ui-ux-pro-max-skill`

**Referências consultadas:** `README.md`, `skill.json`, `src/ui-ux-pro-max/data/ux-guidelines.csv` e a listagem de `src/ui-ux-pro-max/data/`.

**Versão e licença:** `skill.json` declara **2.15.0** e **MIT**; a API retorna como release mais recente `v2.15.0`, publicada em 13 de agosto de 2026. O README anuncia coleções de estilos, paletas, pares tipográficos e diretrizes. O CSV consultado inclui heurísticas sobre navegação, links profundos, foco em conteúdo e movimento.

- **Já existente localmente:** princípios próximos estão em [SKILL.md](skills/ux-ui-intelligence/SKILL.md), que pede contexto, estados relevantes, acessibilidade e controle do usuário. Decisões e referências estão distribuídas no [índice](skills/ux-ui-intelligence/references/INDEX.md), nas fundações visuais e de interação e nos guias de componentes.
- **Lacuna verificável:** a skill local não anuncia nem apresenta um catálogo próprio de estilos, paletas ou pares tipográficos, nem uma tabela pesquisável de recomendações visuais por stack. Isso é uma diferença observável de cobertura, não evidência de que esse catálogo seja necessário ou melhore resultados.
- **Recomendação:** incorporar o **formato de consulta** como possível melhoria futura, caso exista uma necessidade local recorrente por tokens, paletas ou tipografia. Rejeitar a importação em bloco de tabelas de “faça/não faça”.
- **Riscos:** o exemplo de CSV inclui conselhos categóricos e não fornece, nesse trecho, evidência para cada recomendação. Regras genéricas podem conflitar com o contexto do produto. A licença declarada é MIT, mas qualquer reutilização de conteúdo deve preservar os avisos aplicáveis e conferir a licença do arquivo e de seus dados de origem; a existência de `data-provenance.json` justifica verificar essas origens antes de copiar.

## `Leonxlnx/taste-skill`

**Referências consultadas:** `README.md`, `skills/taste-skill/SKILL.md` e `skills/taste-skill/references/layout-v4.md`, além da listagem de referências. O README informa versão **2.5.1**; a release mais recente consultada é `v2.5.1`, de 7 de novembro de 2026. A API declara **MIT**.

O `SKILL.md` impõe regras de casa, como uma seção por tela, arestas alinhadas, fotografias reais, momentos visuais por página, limites para efeitos e regras específicas por tipo de negócio. `layout-v4.md` apresenta uma amostra de 327 sites e descreve percentuais sobre seções visíveis em uma tela. O próprio documento ressalva que a amostra de lugares não inclui lojas locais e que alguns valores são preferência do projeto, não medições.

- **Já existente localmente:** [SKILL.md](skills/ux-ui-intelligence/SKILL.md) orienta seguir o sistema visual e as convenções do projeto, inspecionar a interface existente e propor a menor mudança coerente com o custo observado. As referências locais também tratam hierarquia visual, responsividade e movimento.
- **Lacuna verificável:** a skill local não oferece uma receita de direção de arte para sites comerciais com imagens, composições e seções, nem um catálogo de estilos visuais com esse nível de prescrição.
- **Recomendação:** rejeitar as regras universais de layout e estética. Se houver demanda local por websites de marketing, considerar uma referência opcional e contextualizada para composições ou direção visual, mantendo-a subordinada ao briefing, à identidade existente e às necessidades do público.
- **Riscos:** as regras são deliberadamente rígidas e podem prejudicar conteúdo, acessibilidade ou tarefas quando aplicadas fora do escopo. Os percentuais dependem da amostra e do protocolo descritos pelo próprio projeto; não são uma validação universal. Embora o repositório declare MIT, fotografias, ícones e outros ativos podem ter licenças e créditos próprios. Não reutilizar esses materiais sem confirmar a proveniência e os termos de cada ativo.

## `pbakaus/impeccable`

**Referências consultadas:** `README.md`, `ENGINE_VERSION`, `skill/SKILL.src.md`, `skill/reference/critique-rubric.md` e `skill/reference/audit.md`. A versão de engine consultada é **0.1.27**; a release mais recente é `engine-v0.1.28`, publicada em 19 de novembro de 2026. O README declara **Apache-2.0**.

O README separa comandos de crítica e auditoria. A referência de auditoria descreve checagens implementacionais de acessibilidade, performance e responsividade. A rubrica de crítica inclui avaliação de carga cognitiva. O README também divulga um detector determinístico com regras próprias.

- **Já existente localmente:** a skill local já manda examinar teclado, foco, rótulos, contraste, reflow e movimento reduzido; suas referências cobrem pesquisa, revisão de interface, avaliação e validação. Portanto, os temas centrais não são ausentes.
- **Lacuna verificável:** há uma oportunidade de deixar ainda mais explícito o limite entre **avaliação heurística de design** e **verificação técnica de propriedades observáveis no código ou na interface renderizada**. A skill local menciona ambas, mas o índice não as apresenta como dois tipos distintos de revisão.
- **Recomendação:** incorporar essa distinção de fluxo e saída, com achados técnicos descritos como verificáveis e revisão visual rotulada como julgamento especializado quando não houver pesquisa com usuários. Não importar automaticamente as pontuações, comandos, hooks ou detector.
- **Riscos:** escores 0–4 e níveis P0–P3 dependem de rubricas e julgamentos definidos pelo projeto, não são medidas objetivas por si só. Um detector pode sinalizar falsos positivos ou premiar conformidade superficial. Apache-2.0 permite reutilização sob condições próprias, incluindo avisos e atribuição; confirmar escopo de licença de código, textos e ativos antes de copiar trechos.

## Recomendação consolidada

1. **Manter** como está o núcleo local de evidência, contexto, estados, acessibilidade e validação proporcional ao risco.
2. **Considerar** uma rota local mais explícita para distinguir revisão heurística da auditoria técnica verificável.
3. **Considerar**, se houver demanda de produto, referências opcionais para sistemas visuais e direção de arte, sem transformar preferências dos projetos externos em regras padrão.
4. **Não copiar** tabelas, imagens, dados, rubricas ou código antes de verificar a licença do item específico, a atribuição exigida e a proveniência das fontes.
5. **Não tratar** números, exemplos ou regras publicadas pelos projetos como evidência independente de eficácia.

**Nenhum arquivo foi alterado.**