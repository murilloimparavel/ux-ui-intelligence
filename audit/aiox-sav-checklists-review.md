# Revisão dos checklists do design-squad-sav

## Base da comparação

Li integralmente os **22 arquivos** listados abaixo. Comparei-os com as rotas e fundamentos relevantes de `ux-ui-intelligence`: `references/foundations/evaluation-and-validation.md`, `references/foundations/collaboration-and-handoffs.md`, `references/workflows/validate-and-report.md`, `references/foundations/visual-ui.md` e `references/foundations/visual-systems-and-engineering.md`.

**Classe:** Compatível = alinhamento substancial; Parcial = útil, mas precisa de escopo, exceções ou precisão; Divergente = contém regra que pode conflitar com critérios normativos ou princípios da skill. Estas são revisões do conteúdo estático dos checklists, não auditorias de produto nem certificação WCAG.

## Acessibilidade

| Caminho lido | Classe | Justificativa |
|---|---|---|
| `checklists/accessibility/a11y-aria-and-semantics.md` | Parcial | Prioriza HTML nativo, labels e uso contido de ARIA, alinhado à skill. Hierarquia de heading sem saltos e landmarks em toda página são heurísticas, não prova isolada de falha WCAG; axe/WAVE sem erros não garante comportamento. Verificar nome/role/estado computados e interação real, em contexto. |
| `checklists/accessibility/a11y-color-contrast.md` | Divergente | Aplica 4.5:1 indiscriminadamente a placeholders e 3:1 a ícones/UI, exige teste de todas combinações em simulador de daltonismo e “contraste suficiente” para disabled. Critérios e exceções variam por tipo/estado/uso; medir pares reais e critérios WCAG aplicáveis (incluindo foco/selected quando relevante), sem impor simulação a cada cor. |
| `checklists/accessibility/a11y-keyboard-and-focus.md` | Parcial | Cobertura de foco, operação por teclado, traps e retorno do modal é valiosa. Escape em tooltips/dropdowns/overlays e setas em menus não se aplicam universalmente; conferir padrão/tipo do widget e APG quando customizado. Verificar fluxo real e comportamento do foco, não cumprir uma lista de teclas indistinta. |
| `checklists/accessibility/a11y-motion-and-reduced-motion.md` | Divergente | Requer prefers-reduced-motion em “todas” animações, timings de 200-500ms, pause de carrossel e apresenta 3 flashes/s como única regra de risco. Distinguir animação disparada por interação (2.3.3 é AAA), conteúdo que se move/pisca automaticamente (2.2.2) e risco de flash (2.3.1); escolher critérios/alternativas conforme conteúdo e contexto. Duração não é universal. |
| `checklists/accessibility/a11y-screen-reader-audit.md` | Parcial | Advoga teste manual real e fluxo completo, além de verificar labels, status, tabelas e foco. Exigir dois leitores de tela em toda auditoria e sempre cobrir login/principal/checkout é excessivo. Selecionar combinações de browser/OS/AT, tarefas e estados a partir de plataformas suportadas e risco; registrar versões e combinações não testadas. |
| `checklists/accessibility/a11y-touch-target-audit.md` | Divergente | Chama 44×44px de mínimo WCAG 2.5.5, mistura 48dp de Material e severidade de 24px. WCAG 2.5.5 (44 CSS px) é AAA; WCAG 2.2 AA 2.5.8 usa 24×24 CSS px com exceções. Separar requisito aplicável de alvo ergonômico/recomendado, unidade e plataforma, e não exigir teste em dispositivo real para cada controle sem proporção ao risco. |
| `checklists/accessibility/a11y-wcag-audit.md` | Divergente | Declara WCAG 2.1 AA fixo e conformidade legal generalizada; critérios misturam AA, boas práticas e severidade simplificada (p.ex. abaixo de 3:1 em qualquer fluxo). A skill usa WCAG 2.2 e manda selecionar critérios aplicáveis ao conteúdo/tarefa/alvo, confirmar texto e exceções normativas e não alegar conformidade completa por checklist, scan ou amostra parcial. Registrar critérios, método, estados, versões/AT, exclusões e limites. |

## UI

| Caminho lido | Classe | Justificativa |
|---|---|---|
| `checklists/ui/ui-component-consistency.md` | Divergente | Manda estilos e comportamento idênticos em todas as telas e reprova componentes diferentes. Consistência vale para contratos repetidos; variação de tarefa, plataforma e contexto pode ser legítima. Confirmar consumidores e propósito antes de consolidar, e não exigir tokens em todo valor. |
| `checklists/ui/ui-dark-mode-quality.md` | Parcial | Verificar contraste, tokens semânticos, temas e regressão em ambos os modos é útil. “Não preto puro”, elevação sempre por clareza e transição suave como regras universais não decorrem da necessidade do produto; respeitar preferência/override quando suportados, comparar estados renderizados e reduced motion. Benefícios de fadiga/legibilidade não são garantidos pelo simples modo escuro. |
| `checklists/ui/ui-data-visualization-quality.md` | Compatível | Recomenda escolha de gráfico adequada, escala/unidade, dados ausentes, locale, acessibilidade e cautela com eixo zero “quando apropriado”. Condicionar exportação e animação a necessidade e verificar interpretação e precisão na tarefa real; checklist não prova que visualização acelera decisão. |
| `checklists/ui/ui-iconography-quality.md` | Parcial | Consistência do set, legibilidade no contexto e export SVG podem ajudar. Nem todo ícone requer aria-label/alt (decorativos devem ser ignorados; ícones acionáveis precisam de nome acessível no controle); 16/20/24px e pixel-perfect não são universais, e significado não precisa ser reconhecível sem label em ação ambígua. |
| `checklists/ui/ui-spacing-and-grid.md` | Parcial | Grid responsivo, agrupamento e ritmo são prompts úteis. Exigir todos os espaçamentos na escala e nenhum valor fora dela pode tokenizar exceções legítimas; baseline grid, proporção e max-width precisam seguir conteúdo, plataforma e tarefa, não regra universal. |
| `checklists/ui/ui-states-and-feedback.md` | Divergente | Prescreve hover, loading, error, success e empty para todos os interativos, opacidade para disabled, feedback haptic/sonoro e Storybook. Muitos estados só se aplicam a operações assíncronas ou dados que podem estar vazios; hover não é universal em touch. Definir estados significativos, erro/recuperação, foco e feedback de acordo com o contrato. Cor não deve ser o único sinal. |
| `checklists/ui/ui-visual-hierarchy.md` | Parcial | Hierarquia, foco visual, contraste e revisão em telas diferentes são úteis. “Um único ponto focal” e F/Z pattern prescrevem layout sem tarefa/conteúdo; squint test é heurística, não evidência de compreensão. Avaliar ordem e prioridade com tarefa real e conteúdo representativo. |

## Handoff

| Caminho lido | Classe | Justificativa |
|---|---|---|
| `checklists/handoff/handoff-assets-export.md` | Parcial | Formatos e otimização condicionais por plataforma, manifesto e reprodutibilidade ajudam handoff. Exigir 1x/2x/3x, favicon todos tamanhos, formatos fixos e Lottie em toda entrega é excessivo; seguir alvos/dispositivos e pipeline existentes e registrar licença/origem de fontes/assets quando aplicável. |
| `checklists/handoff/handoff-edge-cases-documented.md` | Parcial | Inclui estados de vazio, erro, retry, permissão, locale e texto longo, alinhados à cobertura de estados e recuperação. Exigir todos os cenários (incluindo concurrency) e design visual para cada edge case força trabalho sem evidência; priorizar por risco/tarefa e documentar limites/plataformas suportadas. |
| `checklists/handoff/handoff-qa-with-dev.md` | Parcial | QA em staging, estados, conteúdo longo e acompanhamento de bugs alinhados a validação. “Todos breakpoints/estados” e comparação pixel a pixel não são proporcionais; determinar amostra representativa, evidência (viewport, estado, ambiente) e limites, além de interação/acessibilidade. SLA e ferramentas de regressão são decisão operacional, não requisito de cada handoff. |
| `checklists/handoff/handoff-specs-and-redlines.md` | Parcial | Especificar responsive, estados, overflow e walkthrough reduz ambiguidades. Exigir que todas as cores/espaçamentos estejam em tokens é indevido se token não existe/não é adequado; um hex pode ser evidência explícita de proposta. Informar contrato e fonte do valor e registrar token ou exceção, sem forçar tokenização. |
| `checklists/handoff/handoff-token-sync.md` | Divergente | Prescreve igualdade de token entre design e código em todas as plataformas, criação de qualquer token faltante antes do handoff e automação. Tokens podem ter diferenças deliberadas por plataforma/tema; não criar token sem benefício compartilhado. Mapear papel semântico, consumidor, estado e implementação, registrar exceções e suportar migração/depreciação. |
| `checklists/handoff-quality.md` | Parcial | Verifica telas/estados, interação, responsividade, erros/vazios, assets, conteúdo aprovado, acessibilidade e walkthrough. “Todos os screens e states do flow” pode exceder o escopo; selecionar estados/artefatos necessários à implementação, explicitar unknowns e marcar o que não foi validado. |

## Checklists transversais lidos

| Caminho lido | Classe | Justificativa |
|---|---|---|
| `checklists/accessibility-quality.md` | Divergente | É um gate amplo de WCAG 2.1 AA, 44px, VoiceOver/NVDA/TalkBack e documentação por componente para toda fase. Mistura requisito, recomendação e rotina de teste e sugere conformidade geral. Atualizar para critérios aplicáveis (WCAG 2.2 e nível/escopo acordado), testes proporcionais e resultados com limites; scan automático ou lista preenchida não certifica produto. |
| `checklists/ui-visual-quality.md` | Parcial | Alinhamento à marca, hierarquia, contraste, estados, grid e revisão em resoluções são úteis. “Pixel-perfect”, tokens/escala obrigatórios e fidelidade visual abstrata não demonstram usabilidade. Avaliar conteúdo e tarefa em ambiente/renderização real, estados suportados e pequenas diferenças intencionais. |
| `checklists/handoff-quality.md` | Parcial | Bom conjunto de artefatos para colaboração, com edge cases, conteúdo, acessibilidade, critérios de aceite e walkthrough. Não tornar todos os estados/telas obrigatórios; handoff deve conter o mínimo necessário à próxima decisão/implementação, com evidências, decisões em aberto e limites. |

## Síntese

Os checklists cobrem temas importantes de teclado, leitores de tela, foco, estados, contraste, modos, edge cases e comunicação design/engenharia. As correções prioritárias são: distinguir requisito normativo WCAG de orientação e alvo recomendado; usar WCAG 2.2 e critérios aplicáveis, sem declarar conformidade a partir de scan/checklist; verificar estados reais e combinações representativas; e substituir “todos/todas”, igualdade absoluta, pixel-perfect e escalas fixas por critérios proporcionais ao escopo, risco, tarefa e plataformas suportadas.
