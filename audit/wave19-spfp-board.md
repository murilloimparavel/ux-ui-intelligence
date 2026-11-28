# Wave 19: SPFP brand board

Lido integralmente `spfp-branding/outputs/brand-board.html` (639 linhas). Análise documental do HTML/CSS/SVG inline; não foi aberto em browser, não testei viewport, fontes externas, cores, acessibilidade nem compatibilidade de renderização.

| `caminho` | decisão | evidência/comparação |
|---|---|---|
| `outputs/brand-board.html` | Manter como apresentação conceitual versionada; resolver conflitos e claims antes de tratar como guideline canônico | O board reúne logo, paleta, tipografia, dois modos do Finn e exemplos de voz, ligando decisões visuais a contextos de produto. Isso é útil e compatível com `brand-to-interface`, que pede exemplos reais, estados, fontes/status e claims substanciadas. Porém a v1.0 do board contrasta com v1.1 e assets já vistos: tagline e paleta/ícone (F versus seta), avatar/modos e lista de agentes; status “Aprovado” coexistindo com instruções de implementação. Inclui claims comparativos (“diferente dos outros apps”), cálculos/recomendações financeiras e métricas como se fossem copy real, sem fonte ou dados. O CSS tem layout em grids e paddings largos; sem media queries visíveis no trecho final, responsividade ainda precisa renderização. Fonts carregadas remotamente podem cair em fallback. Não comprova uso de marca, acessibilidade, contraste, licença nem usabilidade. Resolver versionamento/source of truth, classificar copy numérica como placeholder, mapear tokens e validar pares/estados e layout em consumidores antes de promover. |

Examinado em texto integral; não foi validado visualmente em navegador.
