-- ==========================================================================
-- Chamado j3: ticket medio por categoria (Financas)
-- Corrija a consulta AQUI e rode:  make sql f=chamados/j3.sql  ;  make conferir c=j3
-- ==========================================================================
DROP VIEW IF EXISTS chamados.ticket_medio;

CREATE VIEW chamados.ticket_medio AS
-- BUG: usa TODOS os pedidos, inclusive os de valor impossivel (negativo, zero
-- ou absurdo). Esses erros de digitacao distorcem a media de algumas categorias.
SELECT categoria,
       round(avg(valor_total), 2) AS ticket_medio
FROM loja.pedidos
WHERE categoria IS NOT NULL
GROUP BY categoria
ORDER BY categoria;