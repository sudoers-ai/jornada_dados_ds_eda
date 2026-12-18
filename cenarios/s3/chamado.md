# O faturamento do mês atual despencou — reporto queda?

**De:** Rafaela, da Controladoria

> No painel de faturamento mensal (a view `chamados.faturamento_mensal`) o **mês atual**
> aparece despencando: vinha na casa dos milhões e caiu para uns R$ 120 mil. A diretoria
> quer que eu reporte a queda. Antes de eu mandar isso: a queda é de verdade, ou o mês
> ainda não fechou? Preciso de um painel que deixe claro **em qual mês dá para confiar** e
> em qual não.

**Está resolvido quando:** a view tem o faturamento de cada mês com os números certos e marca como completo só os meses que já fecharam.

## O que você recebeu

* a view `chamados.faturamento_mensal`, com as colunas `mes`, `faturamento` e `completo`, já no banco;
* o arquivo **`chamados/s3.sql`**, que a cria. É nele que você trabalha (no JupyterLab: pasta `chamados`, na raiz).

## Como resolver

Este é um chamado 🔴 Sênior: o pedido diz o que precisa acontecer, e o como é decisão sua.

1. Veja o painel: `SELECT * FROM chamados.faturamento_mensal ORDER BY mes;` e repare na última linha.
2. Descubra até quando a base tem dados (a foto é de 2026-09-01) e decida quais meses já fecharam.
3. Corrija a coluna `completo` em `chamados/s3.sql`, salve, recrie e confira (`make conferir c=s3`).

Não mexa na base `loja`: o problema está na consulta.
