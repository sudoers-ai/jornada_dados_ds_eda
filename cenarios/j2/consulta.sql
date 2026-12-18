-- ==========================================================================
-- Chamado j2: taxa de devolucao por categoria (Operacoes)
-- Corrija a consulta AQUI e rode:  make sql f=chamados/j2.sql  ;  make conferir c=j2
-- ==========================================================================
DROP VIEW IF EXISTS chamados.devolucao_categoria;

CREATE VIEW chamados.devolucao_categoria AS
-- BUG: junta com loja.itens so para pegar a categoria. Um pedido com 3 itens
-- vira 3 linhas, e pedidos com muitos itens pesam mais na conta: o grao deixou
-- de ser o PEDIDO e virou o ITEM.
SELECT i.categoria,
       round(100.0 * avg((p.devolvido)::int), 1) AS taxa_devolucao
FROM loja.pedidos p
JOIN loja.itens i ON i.id_pedido = p.id_pedido
GROUP BY i.categoria
ORDER BY i.categoria;