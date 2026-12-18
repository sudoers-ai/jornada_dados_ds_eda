# Vamos sinalizar os clientes que mais devolvem?

**De:** Marta, da Prevenção a Fraude

> Puxei a devolução por cliente na view `chamados.cliente_devolucao` e tem gente com **taxa
> altíssima**, 40% ou mais. A ideia é sinalizar os piores para o atendimento ficar de olho.
> Antes de eu mandar essa lista: dá para confiar nessas taxas? Não quero marcar um cliente
> como problemático à toa. Preciso de uma lista em que a taxa seja **confiável**.

**Está resolvido quando:** a view mostra todos os clientes com os números certos e marca como confiável só aqueles com pedidos suficientes para a taxa valer alguma coisa.

## O que você recebeu

* a view `chamados.cliente_devolucao`, com as colunas `id_cliente`, `pedidos`, `taxa_devolucao` e `confiavel`, já no banco;
* o arquivo **`chamados/s2.sql`**, que a cria. É nele que você trabalha (no JupyterLab: pasta `chamados`, na raiz).

## Como resolver

Este é um chamado 🔴 Sênior: o pedido diz o que precisa acontecer, e o como é decisão sua.

1. Veja a lista de hoje: `SELECT * FROM chamados.cliente_devolucao ORDER BY taxa_devolucao DESC;` e repare em quantos pedidos tem cada cliente do topo.
2. Decida a partir de quantos pedidos você confia na taxa de um cliente.
3. Corrija a coluna `confiavel` em `chamados/s2.sql`, salve, recrie e confira (`make conferir c=s2`).

Não mexa na base `loja`: o problema está na consulta.
