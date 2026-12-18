-- ==========================================================================
-- Chamado s3: faturamento mensal, com mes completo (Controladoria)
-- Corrija a consulta AQUI e rode:  make sql f=chamados/s3.sql  ;  make conferir c=s3
-- O original fica em cenarios/s3/consulta.sql.
-- ==========================================================================
DROP VIEW IF EXISTS chamados.faturamento_mensal;

CREATE VIEW chamados.faturamento_mensal AS
SELECT date_trunc('month', dt_venda)::date AS mes,
       round(sum(valor_total), 2)          AS faturamento,
       true                                AS completo
FROM loja.pedidos
WHERE valor_total > 0 AND valor_total <= 1000000
GROUP BY 1
ORDER BY 1;
