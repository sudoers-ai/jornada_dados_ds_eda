# O ticket médio deu negativo numa categoria

**De:** Rafaela, da Controladoria

> Preciso do **ticket médio (valor médio do pedido) por categoria** para o fechamento.
> Fiz a view `chamados.ticket_medio`, mas apareceu categoria com **ticket negativo** e
> outra com um valor absurdo, de milhões. Deve ter pedido com valor errado no meio.
> Preciso do ticket médio **só dos pedidos com valor válido** (nada de valor zero,
> negativo ou absurdo).

**Está resolvido quando:** a view tem uma linha por categoria e o ticket médio de cada uma ignora os valores impossíveis.

## O que você recebeu

* a view `chamados.ticket_medio`, já no banco;
* o arquivo **`chamados/j3.sql`**, que a cria.

## Como resolver

1. Ache os valores impossíveis: `SELECT min(valor_total), max(valor_total) FROM loja.pedidos;`
2. Corrija a consulta em `chamados/j3.sql`, salve, recrie e confira (`make conferir c=j3`).

Não mexa na base `loja`: o problema está na consulta (os dados com erro ficam na base; a análise é que tem de filtrá-los).

<!-- videos:inicio -->
## 💡 Dica de apoio (grátis)

Esta dica é grátis: o material explica o conceito por trás do chamado, não a resposta.

- [Qualidade de Dados  Negócio Define, Você Executa!](https://www.youtube.com/shorts/Hg0D4-jEIWA) — corte rápido
<!-- videos:fim -->
