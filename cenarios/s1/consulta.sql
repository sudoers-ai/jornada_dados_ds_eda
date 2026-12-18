-- ==========================================================================
-- Chamado s1: o motor da alta de devolucoes (Diretoria)
--
-- A view compara, para cada suspeito (canal, transportadora, categoria), o
-- periodo anterior com os ultimos 45 dias (a partir de 2026-07-18).
-- Corrija AQUI e rode:  make sql f=chamados/s1.sql  ;  make conferir c=s1
-- O original fica em cenarios/s1/consulta.sql.
-- ==========================================================================
DROP VIEW IF EXISTS chamados.motor_da_alta;

CREATE VIEW chamados.motor_da_alta AS
WITH base AS (
    SELECT (devolvido)::int                     AS dev,
           (dt_venda >= DATE '2026-07-18')      AS recente,
           canal, transportadora, categoria
    FROM loja.pedidos
),
dims AS (
    SELECT 'canal'          AS dimensao, canal          AS grupo, dev, recente FROM base WHERE canal IS NOT NULL
    UNION ALL
    SELECT 'transportadora', transportadora, dev, recente FROM base WHERE transportadora IS NOT NULL
    UNION ALL
    SELECT 'categoria',      categoria,      dev, recente FROM base WHERE categoria IS NOT NULL
)
SELECT dimensao, grupo,
       sum(dev) FILTER (WHERE NOT recente)                                   AS antes,
       sum(dev) FILTER (WHERE recente)                                       AS depois,
       sum(dev) FILTER (WHERE recente) - sum(dev) FILTER (WHERE NOT recente) AS variacao
FROM dims
GROUP BY dimensao, grupo
ORDER BY variacao DESC;
