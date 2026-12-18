-- objeto: chamados.idade_media
WITH certo AS (
    SELECT round(avg(idade), 1)                                   AS idade_media,
           round(100.0 * count(idade) / count(*), 1)              AS pct_preenchido
    FROM loja.pedidos
),
aluno AS (SELECT idade_media, pct_preenchido FROM chamados.idade_media)
SELECT v.ok, v.texto FROM certo c, aluno a, LATERAL (VALUES
    (1, a.idade_media = c.idade_media,
        CASE WHEN a.idade_media = c.idade_media THEN 'a idade média é só de quem tem idade'
             ELSE 'a idade média ainda está contando quem não tem idade (não use COALESCE para 0)' END),
    (2, a.pct_preenchido = c.pct_preenchido,
        CASE WHEN a.pct_preenchido = c.pct_preenchido THEN 'o percentual de preenchimento está certo'
             ELSE 'o percentual de preenchimento está errado: conte as idades de verdade, não o total' END)
) v(i, ok, texto) ORDER BY v.i;