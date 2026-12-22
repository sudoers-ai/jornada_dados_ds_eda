# As vendas caíram mesmo em agosto?

**De:** Eduardo, da Diretoria Comercial

> Puxei as vendas de **Eletronicos** mês a mês na view `chamados.vendas_eletronicos`, e o
> número vem **caindo**, com **agosto no fundo do poço** entre os meses já fechados.
> A diretoria já fala em encolher a categoria. Antes de eu levar isso: a **venda** caiu mesmo (menos gente comprando), ou tem
> alguma coisa torta na conta? Preciso saber quantos pedidos de Eletronicos a gente de fato
> **vendeu** em cada mês.

**Está resolvido quando:** a view tem uma linha por mês e o número de cada mês é o das vendas que de fato aconteceram.

## O que você recebeu

* a view `chamados.vendas_eletronicos`, já no banco;
* o arquivo **`chamados/p1.sql`**, que a cria. É nele que você trabalha (no JupyterLab: pasta `chamados`, na raiz).

## Como resolver

Este é um chamado 🟡 Pleno: o pedido traz só o sintoma, e a causa é sua para descobrir.

1. Veja o que a view dá hoje: `SELECT * FROM chamados.vendas_eletronicos ORDER BY mes;`
2. Em agosto, compare com quantos pedidos de Eletronicos de fato foram feitos no mês.
3. Corrija a consulta em `chamados/p1.sql`, salve, recrie (`make sql f=chamados/p1.sql`) e confira (`make conferir c=p1`).

Não mexa na base `loja`: o problema está na consulta.
