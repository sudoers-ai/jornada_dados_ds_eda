-- ==========================================================================
-- Chamado p2: o ticket tipico por categoria (Financas)
-- Corrija a consulta AQUI e rode:  make sql f=chamados/p2.sql  ;  make conferir c=p2
-- O original fica em cenarios/p2/consulta.sql.
-- ==========================================================================
DROP VIEW IF EXISTS chamados.ticket_tipico;

CREATE VIEW chamados.ticket_tipico AS
-- o ticket tipico (valor do pedido) de cada categoria
-- (os valores impossiveis ja ficam de fora: valor_total > 0 e <= 1.000.000)
SELECT categoria,
       round(avg(valor_total), 2) AS ticket
FROM loja.pedidos
WHERE categoria IS NOT NULL
  AND valor_total > 0 AND valor_total <= 1000000
GROUP BY categoria
ORDER BY categoria;
