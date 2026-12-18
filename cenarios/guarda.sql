-- Os dados da base loja nao podem mudar: o chamado se resolve na CONSULTA, no
-- schema chamados, sem mexer na base. A foto e fixa (2026-09-01), entao estas
-- contagens sao sempre as mesmas. (BAKE_* sao calibrados na primeira carga.)
SELECT ok, texto FROM (
  SELECT 1 AS i,
         (SELECT count(*) FROM loja.pedidos) = (SELECT count(*) FROM public.fato_ciclo_pedido) AS ok,
         'loja.pedidos tem o mesmo numero de pedidos do DW' AS texto
  UNION ALL
  SELECT 2,
         (SELECT count(*) FROM loja.itens) = (SELECT count(*) FROM public.fato_pedidos),
         'loja.itens tem o mesmo numero de itens do DW'
  UNION ALL
  SELECT 3,
         (SELECT count(*) FROM loja.pedidos WHERE idade IS NULL)
           = (SELECT count(*) FROM loja.pedidos WHERE canal = 'app_novo'),
         'a ausencia de idade continua colada no canal app_novo'
  UNION ALL
  SELECT 4,
         (SELECT count(*) FROM loja.pedidos WHERE devolvido) = 388,
         'o numero de pedidos devolvidos na base esta intacto (para voltar: make carregar args=--limpar)'
  UNION ALL
  SELECT 5,
         (SELECT round(sum(valor_total)) FROM loja.pedidos) = 194637345,
         'a soma dos valores da base esta intacta (para voltar: make carregar args=--limpar)'
) v ORDER BY i;