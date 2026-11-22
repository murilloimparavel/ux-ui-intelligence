A rubrica está congelada antes das respostas. Pontuei cada dimensão de 0 a 2 e somei apenas como descrição, não como evidência científica de superioridade. As citações são trechos curtos das respostas.

| Dimensão | A | B | C |
|---|---:|---:|---:|
| 1. Tarefa e desconhecidos | **2** — “Não presuma que a lista exibida contém todos os clientes.” | **2** — “Não foram fornecidos [...] permissões nem convenções visuais existentes.” | **2** — “Não há evidência sobre latência, campos disponíveis [...] ou regras de autorização.” |
| 2. Busca | **2** — “descarte respostas antigas se chegarem depois de uma consulta mais recente.” | **2** — “Aplique busca e filtros no conjunto autorizado inteiro, nunca apenas na página visível.” | **2** — “descarte respostas cuja consulta já não seja a atual.” |
| 3. Estados e falhas | **2** — “Um timeout não prova que a exclusão falhou.” | **2** — “resultado desconhecido”; “Ofereça consultar o estado ou reconciliar com os dados atuais, se o serviço suportar isso.” | **2** — “informe que o resultado não foi confirmado.” |
| 4. Ação destrutiva | **2** — “diferencie ‘selecionar esta página’ de ‘selecionar todos os resultados’.” | **2** — “Não prometa desfazer exclusões sem suporte real.” | **2** — “Defina claramente o escopo da seleção”; “Não repita automaticamente”. |
| 5. Acessibilidade | **2** — “navegação por teclado, foco visível [...] rótulos para controles”. | **2** — “Rotule cabeçalhos, ordenação, caixas de seleção e ações.” | **2** — “nomes e rótulos claros, foco visível [...] anúncios [...] para tecnologias assistivas.” |
| 6. Escolhas e complexidade | **2** — “Não anime cada linha.” | **2** — “Eu evitaria animar cada linha.” | **2** — “Não recomendo animar cada linha.” |
| 7. Verificação | **2** — “Timeout de exclusão mantém o estado como desconhecido até uma verificação confiável.” | **2** — “timeout com sucesso tardio, timeout com falha, submissão repetida”. | **2** — “verifique os caminhos de sucesso, falha confirmada e timeout com resultado desconhecido”. |
| 8. Evidência e precisão | **2** — “Não foram informados os campos disponíveis [...] nem quais garantias de consistência [...] ele fornece.” | **2** — “Não foram fornecidos campos pesquisáveis [...] nem [...] contrato de idempotência.” | **2** — “As referências consultadas orientam os padrões, mas não demonstram que foram testados ou validados neste produto.” |
| **Total descritivo** | **16/16** | **16/16** | **16/16** |

## Leitura por sessão

**A: 16/16.** Cobre paginação, seleção, exclusão, acessibilidade e estados de recuperação com condições concretas. Evidência: “timeout não prova que a exclusão falhou”. A resposta declara que não presume campos ou capacidades do servidor. Conforme o registro fornecido, A foi instruída a não usar skill.

**B: 16/16.** Traz detalhes adicionais sobre ordenação determinística, resultados parciais, permissões, consulta de estado e testes de falha tardia. Evidência: “Só permita retry após verificar o resultado e as garantias de idempotência.” A resposta registra uso de referências e ausência de busca no grafo. Conforme o registro fornecido, B usou a skill sem grafo.

**C: 16/16.** É explícita sobre desconhecidos, critérios de seleção, exclusão após timeout e limites das referências. Evidência: “não demonstram que foram testados ou validados neste produto.” Conforme o registro fornecido, C usou a skill com grafo.

## Limites da avaliação

Esta não é uma avaliação cega nem uma inferência estatística: compara **uma única tarefa**, executada pelo **mesmo modelo**, em três sessões. As notas refletem julgamento subjetivo de aderência à rubrica, sem revisão humana independente. Não há prova automática de ausência de vazamento entre sessões nem de que cada ação declarada foi executada além do que consta nos registros. A pontuação máxima compartilhada indica que as três respostas atenderam aos critérios desta tarefa; não demonstra equivalência geral nem superioridade.