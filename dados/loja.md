# 📦 A base de análise: schema `loja`

> ⬅️ [README principal](../README.md)

Esta disciplina não re-modela o Data Warehouse (isso é a disciplina de modelagem). Aqui
você **explora** um extrato já pronto, como ele chega na vida real: uma linha por pedido,
com o rótulo de devolução já maturado.

A base vem do Data Warehouse da Liga (o mesmo da disciplina de modelagem — o contrato está
em [`dw.dbml`](./dw.dbml)) e é achatada no schema `loja` durante a carga.

## `loja.pedidos` — uma linha por pedido

| Coluna | O que é |
|---|---|
| `id_pedido` | chave do pedido |
| `dt_venda` | data da compra |
| `id_cliente` | cliente |
| `uf` | UF de destino |
| `canal` | canal de compra (`app_novo`, `web`, `loja_fisica`) |
| `idade` | idade do cliente |
| `categoria` | categoria do pedido (do item de maior valor) |
| `transportadora` | quem entrega; é definida no despacho, quando o pedido entra no caminhão (pedido ainda não enviado vem sem) |
| `forma_pagamento` | forma de pagamento |
| `valor_total` | valor do pedido (há erros de digitação plantados) |
| `peso_kg` | peso do pedido |
| `dias_atraso` | atraso na entrega, em dias |
| `status` | situação do pedido |
| `devolvido` | **o alvo**: o pedido voltou? |
| `dt_devolucao` | data da devolução (se houve) |
| `motivo_devolucao` | motivo da devolução (se houve) |

## `loja.itens` — uma linha por item

Para a análise de cestas (etapa 5): `id_pedido`, `categoria`, `produto`, `qtde`,
`valor_total`.

## Determinismo

A base sai **igual em qualquer máquina**: a foto é fixa (2026-09-01) e o "acaso" dos
plantios vem de uma função hash da chave do pedido (`loja.u`), nunca de `random()`. Rodar
`make carregar args=--limpar` duas vezes dá exatamente a mesma base.
