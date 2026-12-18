# Cada diretor tem uma causa para as devoluções

**De:** Teresa, diretora de Operações

> As devoluções subiram nos últimos 45 dias e cada diretor chegou com uma teoria: um diz que
> é a **transportadora** (a Barato Fretes); outro, que é o **app novo** (os clientes que ele
> cadastra sem idade); outro, que é **cliente mal cadastrado**. Eu não quero palpite, quero
> dado. Monte uma view, a `chamados.motor_da_alta`, que compare os últimos 45 dias com o
> período anterior para **cada suspeito** e me diga, com número, **o que de fato puxou a
> alta** — e o que é só conversa de reunião.

**Está resolvido quando:** a view cobre os três suspeitos (canal, transportadora e categoria) com uma comparação justa entre os dois períodos, e aponta quem de fato explica a alta.

## O que você recebeu

* a view `chamados.motor_da_alta`, com as colunas `dimensao`, `grupo`, `antes`, `depois` e `variacao`, já no banco;
* o arquivo **`chamados/s1.sql`**, que a cria. É nele que você trabalha (no JupyterLab: pasta `chamados`, na raiz).

## Como resolver

Este é um chamado 🔴 Sênior: o pedido diz o que precisa acontecer, e o como é decisão sua.

1. Veja o que a view dá hoje: `SELECT * FROM chamados.motor_da_alta ORDER BY variacao DESC;`
2. Pergunte-se se a conta está comparando grupos de tamanhos diferentes de forma justa.
3. Corrija as colunas `antes`, `depois` e `variacao` em `chamados/s1.sql`, salve, recrie e confira (`make conferir c=s1`). O recorte dos últimos 45 dias começa em **2026-07-18** (a foto da base é 2026-09-01).

Não mexa na base `loja`: o problema está na consulta.
