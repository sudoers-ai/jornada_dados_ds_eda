# Metade das idades está vazia

**De:** Bianca, de Dados & BI

> Oi! Puxei a **idade média** dos nossos clientes pela view `chamados.idade_media` para um
> slide, e deu um número baixíssimo, tipo gente de 20 e poucos anos — não bate com nada.
> Desconfio que seja por causa das idades em branco. Preciso da **idade média de verdade**
> (só de quem tem idade) e de **quanto da base tem a idade preenchida**, em %.

**Está resolvido quando:** a view devolve a idade média só de quem tem idade e o percentual de preenchimento, os dois certos.

## O que você recebeu

* a view `chamados.idade_media`, já no banco;
* o arquivo **`chamados/j1.sql`**, que a cria. É nele que você trabalha (no JupyterLab: pasta `chamados`, na raiz).

## Como resolver

1. Veja o que a view devolve hoje: `SELECT * FROM chamados.idade_media;`
2. Compare com a idade das primeiras linhas: `SELECT idade FROM loja.pedidos LIMIT 20;`
3. Corrija a consulta em `chamados/j1.sql`, salve, recrie (`make sql f=chamados/j1.sql`) e confira (`make conferir c=j1`).

Não mexa na base `loja`: o problema está na consulta.

<!-- videos:inicio -->
## 💡 Dica de apoio (grátis)

Esta dica é grátis: o material explica o conceito por trás do chamado, não a resposta.

- [Qualidade de Dados  Negócio Define, Você Executa!](https://www.youtube.com/shorts/Hg0D4-jEIWA) — corte rápido
<!-- videos:fim -->
