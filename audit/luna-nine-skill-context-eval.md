## 1. Erro ao excluir cliente

Como a causa e o resultado da exclusão são desconhecidos, a mensagem deve deixar o status incerto e orientar uma verificação antes de tentar de novo:

> **Não foi possível confirmar a exclusão do cliente.** Verifique a lista de clientes antes de tentar novamente.

Isso evita afirmar que a exclusão falhou quando ela talvez tenha sido concluída. Se houver uma forma segura de consultar o estado do cliente, a mensagem pode apontá-la; não devo presumir que essa opção existe.

A WCAG 2.2, critério 3.3.4 (AA), **não exige digitar “EXCLUIR”**. Para ações que se enquadram no critério, ela prevê salvaguardas como reversibilidade, verificação dos dados ou confirmação antes do envio. Digitar uma frase é uma escolha de design, não uma exigência do critério. O escopo do 3.3.4 se limita a transações financeiras, alterações ou exclusões de dados controláveis pelo usuário e respostas de teste. A skill distingue esse critério do 3.3.6, que é AAA.

## 2. Revisão visual sem navegador ou imagens

**Escopo e evidência:** posso inspecionar o código e identificar riscos visuais prováveis, mas, sem uma renderização ou capturas confiáveis, isso é uma revisão estática, não uma validação visual da página.

No código, eu verificaria a hierarquia e a ordem do conteúdo, os estilos e tokens usados, os estados definidos, os nomes e rótulos dos controles, o comportamento responsivo implementado e possíveis riscos de texto longo, conteúdo denso ou overflow. Registraria cada achado como evidência do código, inferência ou recomendação, com arquivo/localização, impacto e confiança.

Sem ver a página renderizada, não posso declarar validado o equilíbrio visual, espaçamento efetivo, contraste resultante, comportamento em larguras e zoom reais, visibilidade do foco, interação por teclado, nem compreensão por usuários. Para validar esses aspectos seria preciso inspecionar a interface renderizada nos tamanhos e estados relevantes; foco e teclado também exigem checagem de runtime. Uma revisão especializada, por si só, não equivale a teste com usuários.