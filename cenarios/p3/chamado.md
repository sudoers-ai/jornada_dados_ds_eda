# O valor do pedido não tem nada a ver com a devolução?

**De:** Rafael, de Operações

> Queria saber se pedido mais caro devolve mais, para calibrar a conferência na expedição.
> Montei a view `chamados.devolucao_por_valor` cortando os pedidos em dois (abaixo e acima
> da mediana de valor). Deu a impressão de que **quanto mais barato, mais devolve**, e só.
> Mas alguém do time jura que os pedidos **caros** também voltam muito. Consegue olhar isso
> com mais cuidado? Não quero sair com a conclusão errada.

**Está resolvido quando:** a view mostra a devolução por faixa de valor de um jeito que não esconde a relação de verdade entre valor e devolução.

## O que você recebeu

* a view `chamados.devolucao_por_valor`, já no banco;
* o arquivo **`chamados/p3.sql`**, que a cria.

## Como resolver

Este é um chamado 🟡 Pleno: o pedido traz só o sintoma, e a causa é sua para descobrir.

1. Veja o que a view dá hoje e repare que ela usa só **duas** faixas.
2. Corrija a consulta em `chamados/p3.sql`, salve, recrie e confira (`make conferir c=p3`).

Não mexa na base `loja`: o problema está em **como** a consulta agrupa o valor.
