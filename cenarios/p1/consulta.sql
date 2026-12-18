-- ==========================================================================
-- Chamado p1: vendas de Eletronicos, mes a mes (Comercial)
-- Corrija a consulta AQUI e rode:  make sql f=chamados/p1.sql  ;  make conferir c=p1
-- O original fica em cenarios/p1/consulta.sql.
-- ==========================================================================
DROP VIEW IF EXISTS chamados.vendas_eletronicos;

CREATE VIEW chamados.vendas_eletronicos AS
-- vendas de Eletronicos por mes
SELECT date_trunc('month', dt_venda)::date AS mes,
       count(*)                            AS vendas
FROM loja.pedidos
WHERE categoria = 'Eletronicos'
  AND NOT devolvido
GROUP BY 1
ORDER BY 1;
