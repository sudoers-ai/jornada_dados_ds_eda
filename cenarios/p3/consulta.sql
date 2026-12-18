-- ==========================================================================
-- Chamado p3: devolucao por faixa de valor (Operacoes)
-- Corrija a consulta AQUI e rode:  make sql f=chamados/p3.sql  ;  make conferir c=p3
-- O original fica em cenarios/p3/consulta.sql.
-- ==========================================================================
DROP VIEW IF EXISTS chamados.devolucao_por_valor;

CREATE VIEW chamados.devolucao_por_valor AS
-- devolucao por faixa de valor (os valores impossiveis ja ficam de fora)
WITH m AS (
    SELECT percentile_cont(0.5) WITHIN GROUP (ORDER BY valor_total) AS mediana
    FROM loja.pedidos WHERE valor_total > 0 AND valor_total <= 1000000
)
SELECT CASE WHEN valor_total < m.mediana THEN 'abaixo da mediana' ELSE 'acima da mediana' END AS faixa,
       count(*)                                AS pedidos,
       round(100.0 * avg((devolvido)::int), 1) AS taxa_devolucao
FROM loja.pedidos, m
WHERE valor_total > 0 AND valor_total <= 1000000
GROUP BY 1
ORDER BY 1;
