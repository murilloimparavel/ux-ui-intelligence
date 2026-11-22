**Resultado: FAIL parcial.** A consulta PT solicitada funciona no runtime e traz o componente Inbox, a referência correta e a contraindicação `AVOID_WHEN`, mesmo com `types=["component"]`, `max_results=1` e `depth=2`. Porém, a variante EN equivalente não retorna resultados com esse filtro. Além disso, um controle EN não destrutivo também dispara a contraindicação, sinalizando possível falso positivo.

| Consulta | Resultado observado | Contraindicação |
|---|---|---|
| PT: apagar mensagens em massa com recuperação | `UXI-COMP-INBOX` (score 88); referência Inbox | Sim |
| EN: bulk delete messages with undo | Nenhum resultado | Sim |
| PT: organizar mensagens na caixa por prioridade | `UXI-COMP-INBOX` (score 88) | Não |
| EN: organize inbox messages by priority | `UXI-COMP-INBOX` (score 52) | Sim |

A condição exibida recomenda desfazer reversível ou confirmação explícita com escopo quando a ação for destrutiva ou afetar muitos registros. O texto da referência Inbox também orienta mostrar escopo e oferecer desfazer quando viável. O retorno PT inclui esses caminhos, embora `max_results=1` mostre o componente `Inbox and messaging`, não o padrão `Shared inbox and triage queue`.

**Teste inspecionado:** `test_portuguese_bulk_message_deletion_surfaces_safety_with_filter` verifica o ID `UXI-COMP-INBOX` e a presença do `AVOID_WHEN`, mas não cobre variante EN, controle não destrutivo, nem confirmação da referência retornada. Não executei a suíte de testes.

**Aliases:** os aliases PT de Inbox são plausíveis para a consulta principal. `apagar mensagens` é genérico e também pode se aplicar a mensagens fora de uma caixa compartilhada; em contrapartida, `mensagens em massa` está no componente e ajuda o filtro a encontrar Inbox. A variante EN do pedido combina com aliases de bulk deletion, mas não passou pelo filtro `component`. O controle EN acionou a contraindicação apesar de não pedir exclusão, o que indica que a recuperação da condição pode ser ampla demais nesse caso.

Limites: execução local determinística do grafo e inspeção do teste existente. Isto não demonstra recall geral, nem comportamento de busca sem esses filtros e limites em outras consultas. Nenhum arquivo foi modificado.