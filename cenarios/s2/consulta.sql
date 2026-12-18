-- ==========================================================================
-- Chamado s2: devolucao por cliente, com base confiavel (Prevencao)
-- Corrija a consulta AQUI e rode:  make sql f=chamados/s2.sql  ;  make conferir c=s2
-- O original fica em cenarios/s2/consulta.sql.
-- ==========================================================================
DROP VIEW IF EXISTS chamados.cliente_devolucao;

CREATE VIEW chamados.cliente_devolucao AS
SELECT id_cliente,
       count(*)                                AS pedidos,
       round(100.0 * avg((devolvido)::int), 1) AS taxa_devolucao,
       true                                    AS confiavel
FROM loja.pedidos
GROUP BY id_cliente
ORDER BY taxa_devolucao DESC;
