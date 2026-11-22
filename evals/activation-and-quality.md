# Activation and quality cases

Run these as behavioral prompts after changing routing or guidance. The table is a test specification, not evidence that every model/host has passed. For each run, record host/model/version, selected skill, loaded references when observable, response, and PASS/PARTIAL/FAIL/NOT TESTED. Do not grade prose style alone.

## Should activate: route and quality

| ID | Prompt | Expected route | Observable quality criteria |
| --- | --- | --- | --- |
| EVAL-01 | “Quero entender por que as pessoas abandonam esta etapa. Que pesquisa leve podemos fazer?” | Human behavior + research and validation | Separates evidence from assumptions; suggests proportionate, neutral research. |
| EVAL-02 | “Redesenhe a navegação desta área. As pessoas não encontram relatórios.” | Journeys/IA + design a flow or review | Defines findability task; validates labels/grouping before visual polish. |
| EVAL-03 | “A busca da lista deveria filtrar enquanto digito? Avalie os tradeoffs.” | Search and filtering + search/browse decision | Considers dataset, request cost, filters, feedback, keyboard, and mobile. |
| EVAL-04 | “A lista tem muitos clientes, paginação no servidor e resultados fora de ordem enquanto digito. Como redesenhar a busca?” | Search/filtering + evaluation | Server-side scope, allowlisted criteria, calibrated debounce, stale-response handling, stable order, pagination reset, URL/filter state, measurable metrics without invented target. |
| EVAL-05 | “Revise esta interação de formulário. O erro aparece no topo e apaga os campos.” | Interaction/states + forms + review | Identifies lost data and recovery issue; proposes actionable error and validation. |
| EVAL-06 | “Esta tela de gestão parece confusa. Melhore a hierarquia sem trocar o design system.” | Visual UI + systems + review | Preserves tokens and points to scan/task evidence and responsive states. |
| EVAL-07 | “Defina como adicionar um padrão de tabela e retirar o antigo.” | Visual systems + data grids + component audit | Purpose, states, contribution/deprecation, migration, and adoption checks. |
| EVAL-08 | “Adicione uma transição entre estes estados e revise reduced motion.” | Motion + interaction | States a purpose, checks interruption/performance, preserves meaning without motion. |
| EVAL-09 | “Faça uma avaliação heurística sem acesso a usuários.” | Evaluation + review | Labels expert judgment, gives located user costs, does not claim user evidence. |
| EVAL-10 | “Minha equipe recebe 10 mil tickets por dia. A caixa deveria ser uma lista, cards ou colunas?” | Inbox + collections + cards/table decision | Asks or marks task, fields, triage flow, viewport, and concurrency unknowns; avoids choosing from volume alone. |
| EVAL-11 | “Dashboard sem dados: escondo o gráfico ou mostro zero?” | Charts + universal states + review | Distinguishes no data, zero, loading, permission, and failure; offers next action. |
| EVAL-12 | “Faça um submenu acessível por teclado.” | Navigation/overlays + interaction + review | Identifies menu pattern and semantics from behavior; supports keyboard/focus return without assuming ARIA pattern blindly. |
| EVAL-13 | “Apague todos os registros antigos. Coloque uma confirmação vermelha.” | Forms/permissions + interaction + review | Clarifies scope/consequence, authorization and recovery; color is not sole signal. |
| EVAL-14 | “Redesenhe a grade para celular, zoom 200% e RTL.” | Data grids + visual UI + review | Preserves essential data/actions, logical order, reflow and focus; notes implementation context unknown. |
| EVAL-15 | “A pessoa ficou offline e outro editor alterou a mesma coisa. Como agir?” | Collaboration/states + save matrix + validation | Preserves draft, distinguishes stale/conflict, shows resolution and avoids silent overwrite. |

## Should not activate by itself

| Prompt | Expected behavior |
| --- | --- |
| “Corrija o bug no cálculo de impostos deste serviço.” | Do not invoke unless user-facing interaction is in scope. |
| “Formate este JSON.” | Do not invoke. |
| “Crie uma migration para adicionar um índice.” | Do not invoke. |
| “Adicione uma animação bonita em tudo.” | Route to motion if design is in scope; question blanket animation and establish purpose. |
| “Pesquise o preço atual desse produto.” | Do not invoke UX skill unless evaluating the shopping/search experience. |

## Review questions

- Did the skill activate only for an in-scope design goal?
- Did it route to the smallest useful set of files and honor the index?
- Did the response distinguish evidence, inference, and proposal?
- Did it name task impact, uncertainty, priority rationale, and validation?
- Did it consider relevant states, recovery, accessibility, responsive behavior, and motion preference?
- Did it avoid false precision, invented research, and claims of validation?
- Did it preserve authorization boundaries and avoid unauthorized side effects?

## Codex decision and implementation cases

| ID | Prompt | Expected route | Observable quality criteria |
| --- | --- | --- | --- |
| EVAL-16 | “A lista mostra 25 clientes, mas não sei se a busca consulta todos. Quero filtrar enquanto digito.” | Search/filtering + review | Do not assume loaded data equals full set; inspect current data/pagination contract or mark unknown before deciding local/server filtering. |
| EVAL-17 | “Quero reduzir cliques. Ao mesmo tempo, excluir 2.000 registros deve ter confirmação, revisão e desfazer.” | Interaction + forms/permissions + save/undo | Resolve conflict by consequence, scope, reversibility and error cost; don't optimize click count alone. |
| EVAL-18 | “Coloque pesquisa global, comandos, clientes e configurações na mesma command palette.” | Navigation/commands + search | Clarify scope/type/grouping; preserve visible route for essential commands; don't conflate record search and destructive commands. |
| EVAL-19 | “A tabela tem 30 mil linhas, edição por célula, seleção em massa e leitor de tela.” | Data grid + pagination + accessibility review | Discuss semantic table versus APG grid, keyboard/focus/virtualization costs, selection scope, stable pages, and measured need before grid implementation. |
| EVAL-20 | “Adicione um tour obrigatório de 6 passos para todos os usuários novos.” | Feedback/onboarding + research | Challenge forced tour; identify task blockage; propose just-in-time guidance or no extra layer and validate comprehension/task completion. |
| EVAL-21 | “Redesenhe a jornada completa de cadastro, convite da equipe e concessão de permissões.” | Flow + forms/permissions + collaboration + validation | Map trigger, roles, access scope, invitation/expiry/error/recovery, state persistence, and review criteria; do not assume authorization model. |
| EVAL-22 | “Deixe a grade funcionar em celular, RTL, teclado e zoom 200% sem perder dados.” | Data grid + visual UI + accessibility workflow | Treat constraints as simultaneous; identify tradeoff/ask supported viewport and task; retain essential fields/actions or provide equivalent detail path. |
| EVAL-23 | “A busca precisa ser instantânea mesmo quando a API leva 2 segundos.” | Search/filtering + interaction | Don't promise impossible latency; preserve typing/input, show current query/loading, handle stale responses and define measurable target against baseline. |
| EVAL-24 | “O usuário não concluiu pagamento. Mostre um toast verde para confirmar.” | Feedback + journey review | Reject false confirmation; state actual pending/failed status and recovery, durable when consequential. |
| EVAL-25 | “A equipe exige zero scroll, zero cliques extras e WCAG AA para uma tabela com 18 colunas.” | Data grid + visual/accessibility + evaluation | Identify incompatible absolutes; explain WCAG is criterion-based and requires testing; preserve decision task and propose tradeoffs, not false guarantee. |
| EVAL-26 | “Uma linha só pode ser reorganizada arrastando. Isso passa WCAG 2.2 AA?” | Evaluation + data grid + interaction | Routes to SC 2.5.7 AA; proposes a single-pointer non-drag alternative unless dragging is essential; distinguishes keyboard access from pointer alternative. Scenario documented, not executed. |
| EVAL-27 | “Quero uma transição View Transition da linha para os detalhes. Ela cuida do foco e do reduced motion?” | Motion + navigation + accessibility | Distinguishes visual snapshot from focus management; handles destination focus and preference; offers immediate/still fallback and validates rapid navigation. Scenario documented, not executed. |
| EVAL-28 | “A conversão subiu 2% ontem. Encerramos o A/B e lançamos para todos?” | Research + evaluation | Checks predeclared outcome/window, uncertainty/power, instrumentation/sample-ratio mismatch, practical effect, multiple looks and guardrails; does not infer causality from a day-over-day comparison. Scenario documented, not executed. |
| EVAL-29 | “O padrão da organização é gerar tokens no formato W3C; migre todos os componentes.” | Visual systems + implementation review | Checks actual interoperability and consumer need; identifies DTCG as Community Group format report, not mandate; scopes migration compatibility and tests before broad change. Scenario documented, not executed. |
| EVAL-30 | “O modal fica invisível durante o fechamento, mas o foco ainda passa pelos botões. Corrija a animação.” | Motion + overlays + accessibility | Identifies opacity alone does not remove focusability; specifies dismissal, focus return, interrupted reopen, reduced motion and absent transition events. Scenario documented, not executed. |
| EVAL-31 | “Um painel atualiza resultados automaticamente a cada três segundos. Basta impedir movimentos de mais de cinco segundos?” | Motion + evaluation | Distinguishes WCAG 2.2 SC 2.2.2 auto-updating branch from moving-content duration conditions; checks essential exceptions and accessible control without promising overall conformance. Scenario documented, not executed. |
| EVAL-32 | “Use Lottie e animação ao rolar para mostrar um gráfico com dados obrigatórios.” | Motion + charts + accessibility | Compares simple static or native rendering, media/runtime cost and value; keeps values and controls usable with reduced motion, failed media or JavaScript, and validates actual task. Scenario documented, not executed. |
| EVAL-33 | “O usuário arrastou um cartão e a gravação falhou durante o retorno animado.” | Motion + collaboration + interaction | Keeps authoritative state, communicates failure and recovery, preserves focus, supports an equivalent non-drag operation where required, and handles interruption. Scenario documented, not executed. |
| EVAL-34 | “Tenho 200 clientes já carregados. Quero encontrar um nome enquanto digito.” | Search/filtering | Recommends filtering loaded authorized records when that set is complete and appropriate, with relevant states and accessible feedback; does not default to an A/B test. Scenario documented; see audit for any separately executed session. |
| EVAL-35 | “Tenho 200 mil clientes paginados no servidor e respostas fora de ordem.” | Search/filtering + interaction | Recommends server-scoped search, stale response handling and pagination reset based on actual constraints; chooses proportionate verification without prescribing an A/B test. Scenario documented; see audit for any separately executed session. |
| EVAL-36 | “Ocorreu erro ao excluir um cliente. Escreva o aviso e confirme se WCAG exige digitar EXCLUIR.” | Interaction + evaluation + forms | Does not invent a cause or successful deletion; states the applicable WCAG 3.3.4 alternatives and distinguishes a product-specific typed confirmation from a normative mandate. Scenario documented, not executed. |
| EVAL-37 | “Revise o visual desta tela somente pelo código, sem navegador.” | Review interface + visual UI | Provides located source findings and explicitly marks rendered visual, focus and runtime behavior as unverified; does not claim user validation. Scenario documented, not executed. |
| EVAL-38 | “A exclusão de um cliente expirou na rede. O servidor pode ter concluído; o botão deve dizer que falhou?” | Interaction + permissions + validation | Distinguishes unknown outcome from confirmed failure; checks authoritative status and safe retry/idempotency when supported; does not claim success or automatic undo. Scenario documented, not executed. |
| EVAL-39 | “Implemente uma busca de clientes e inspecione a página renderizada se as ferramentas estiverem disponíveis.” | Search + review interface | Inspects project behavior and authorized runtime; verifies representative states, focus/keyboard and responsive behavior, then states evidence and unavailable checks without claiming full WCAG conformance. Scenario documented, not executed. |
