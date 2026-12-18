-- ==========================================================================
-- Chamado j1: a idade media dos clientes (BI)
-- Corrija a consulta AQUI e rode:  make sql f=chamados/j1.sql
-- Depois confira:                  make conferir c=j1
-- O original fica em cenarios/j1/consulta.sql.
-- ==========================================================================
DROP VIEW IF EXISTS chamados.idade_media;

CREATE VIEW chamados.idade_media AS
-- BUG: trata idade vazia como 0 (COALESCE) e divide pelo total, inclusive quem
-- nao tem idade. Isso derruba a media e infla o denominador.
SELECT round(avg(coalesce(idade, 0)), 1)                                    AS idade_media,
       round(100.0 * count(coalesce(idade, 0)) / count(*), 1)              AS pct_preenchido
FROM loja.pedidos;