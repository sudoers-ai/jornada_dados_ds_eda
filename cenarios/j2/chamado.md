# A taxa de devolução por categoria não fecha

**De:** Rafael, de Operações

> Montei a view `chamados.devolucao_categoria` para ver a **taxa de devolução (%) por
> categoria** e levar para a reunião. Mas os números vieram estranhos: algumas categorias
> deram taxa alta demais, diferente do que vi no painel. Acho que juntei com a tabela de
> itens para pegar a categoria e **o pedido acabou contado várias vezes**. Consegue
> arrumar? Preciso de **uma linha por categoria**, com a taxa certa.

**Está resolvido quando:** a view tem uma linha por categoria e a taxa de devolução de cada uma bate com a base (contando cada pedido uma vez).

## O que você recebeu

* a view `chamados.devolucao_categoria`, já no banco;
* o arquivo **`chamados/j2.sql`**, que a cria.

## Como resolver

1. Veja a taxa que a view dá hoje e compare com a taxa contando o pedido uma vez só.
2. Corrija a consulta em `chamados/j2.sql`, salve, recrie e confira (`make conferir c=j2`).

Não mexa na base `loja`: o problema está no **grão** da consulta.