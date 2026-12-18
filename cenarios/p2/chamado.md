# O ticket "típico" de Eletronicos parece alto demais

**De:** Rafaela, da Controladoria

> Montei a view `chamados.ticket_tipico` com o valor médio do pedido por categoria, para
> dizer quanto gasta o cliente típico de cada uma. Mas o de **Eletronicos** (e o de Móveis)
> veio bem acima do que a gente vê no caixa no dia a dia. Os valores impossíveis eu já
> tirei. Mesmo assim o número não representa o cliente de verdade. Consegue me dar o ticket
> **típico**, o do cliente do meio?

**Está resolvido quando:** a view tem uma linha por categoria e o ticket típico de cada uma não se deixa puxar pelos poucos pedidos muito caros.

## O que você recebeu

* a view `chamados.ticket_tipico`, já no banco;
* o arquivo **`chamados/p2.sql`**, que a cria.

## Como resolver

Este é um chamado 🟡 Pleno: o pedido traz só o sintoma, e a causa é sua para descobrir.

1. Olhe os maiores valores de uma categoria suspeita e veja o quanto eles puxam a média.
2. Corrija a consulta em `chamados/p2.sql`, salve, recrie e confira (`make conferir c=p2`).

Não mexa na base `loja`: os pedidos caros são de verdade (não são erro). O que muda é **como** você resume a categoria.
