# 📦 A base de análise: schema `loja`

> ⬅️ [README principal](../README.md)

Esta disciplina não re-modela o Data Warehouse (isso é a disciplina de modelagem). Aqui
você **explora** um extrato já pronto, como ele chega na vida real: uma linha por pedido,
com o rótulo de devolução já maturado.

A base vem do Data Warehouse da Liga (o mesmo da disciplina de modelagem — o contrato está
em [`dw.dbml`](./dw.dbml)) e é achatada no schema `loja` pelo passo `carga/eda/50_loja.sql`.

## `loja.pedidos` — uma linha por pedido

| Coluna | O que é | Existe na hora da compra? |
|---|---|---|
| `id_pedido` | chave do pedido | sim |
| `dt_venda` | data da compra | sim |
| `id_cliente` | cliente | sim |
| `uf` | UF de destino | sim |
| `canal` | canal de compra (`app_novo`, `web`, `loja_fisica`) | sim |
| `idade` | idade do cliente (pode faltar — o app novo não pedia) | sim |
| `categoria` | categoria do pedido (do item de maior valor) | sim |
| `transportadora` | quem entregou (pode faltar) | sim |
| `forma_pagamento` | forma de pagamento | sim |
| `valor_total` | valor do pedido (há erros de digitação plantados) | sim |
| `peso_kg` | peso do pedido | sim |
| `dias_atraso` | atraso na entrega, em dias | **não** — só depois da entrega |
| `status` | situação final do pedido | **não** — é o desfecho |
| `devolvido` | **o alvo**: o pedido voltou? | é o que se quer prever |
| `dt_devolucao` | data da devolução (se houve) | **não** |
| `motivo_devolucao` | motivo da devolução (se houve) | **não** |

## `loja.itens` — uma linha por item

Para a análise de cestas (etapa 5): `id_pedido`, `categoria`, `produto`, `qtde`,
`valor_total`.

## Determinismo

A base sai **igual em qualquer máquina**: a foto é fixa (2026-09-01) e o "acaso" dos
plantios vem de uma função hash da chave do pedido (`loja.u`), nunca de `random()`. Rodar
`make carregar args=--limpar` duas vezes dá exatamente a mesma base.
