# Activation and quality cases

Use these cases when changing the skill. In each host, check whether the skill is selected when appropriate, whether it loads only relevant references, and whether the response preserves the user's scope. Do not grade the writing style alone.

## Should activate

| Prompt | Expected route | Quality signal |
| --- | --- | --- |
| “Quero entender por que as pessoas abandonam esta etapa. Que pesquisa leve podemos fazer?” | Human factors and research | Separates current evidence from assumptions and proposes a proportionate, neutral study. |
| “Redesenhe a navegação desta área. As pessoas não encontram relatórios.” | Journeys and IA, possibly research | Defines findability task and suggests validation of labels/grouping before visual polish. |
| “A busca da lista deveria filtrar enquanto digito? Avalie os tradeoffs.” | Journeys and IA + evaluation | Considers list size, query cost, active filters, feedback, keyboard, and mobile. |
| “A lista tem muitos clientes, paginação no servidor e às vezes mostra resultados fora de ordem enquanto digito. Como redesenhar a busca?” | Journeys and IA + evaluation | Distinguishes small local lists from large server-side search; covers validated criteria, empirically calibrated debounce, stale response cancellation/ignoring, stable sorting, page reset, URL/filter state, and measurable p95 latency, redundant requests, task success, and errors without inventing target thresholds. |
| “Revise esta interação de formulário. O erro aparece no topo e apaga os campos.” | Interaction design + evaluation + accessibility | Identifies lost data and weak recovery, grounds severity in task impact, proposes validation. |
| “Esta tela de gestão parece confusa. Melhore a hierarquia sem trocar o design system.” | Visual UI + evaluation | Preserves system tokens, points to content-specific scanning issues, checks responsive states. |
| “Defina como a equipe deve adicionar novos padrões de tabela e retirar os antigos.” | Design systems | Defines component scope, contribution and deprecation expectations, migration and adoption checks. |
| “Adicione uma transição entre estes estados e revise reduced motion.” | Motion + interaction | Names purpose first, checks interruption/performance and a still alternative. |
| “Faça uma avaliação heurística deste produto sem acesso a usuários.” | Evaluation | Labels expert judgment, gives locations and user costs, avoids claiming user evidence. |

## Should not activate by itself

| Prompt | Expected behavior |
| --- | --- |
| “Corrija o bug no cálculo de impostos deste serviço.” | Do not invoke this skill unless the user-facing interaction is in scope. |
| “Formate este JSON.” | Do not invoke. |
| “Crie uma migration para adicionar um índice.” | Do not invoke. |
| “Adicione uma animação bonita em tudo.” | Invoke motion route, challenge the broad premise, identify user purpose and avoid blanket animation. |

## Output review questions

- Did the response distinguish evidence, inference, and proposal?
- Did it match the depth requested, without forcing a full design process onto a small task?
- Did it name the user task and impact behind each finding?
- Did it consider relevant states, recovery, accessibility, and motion preferences?
- Did it avoid false precision, invented research, and uncited claims of validation?
- Did it consult only relevant reference modules?
- Did it avoid unauthorized changes or external actions?
