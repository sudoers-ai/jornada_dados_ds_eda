-- objeto: chamados.devolucao_categoria
WITH certo AS (
    SELECT categoria, round(100.0 * avg((devolvido)::int), 1) AS taxa
    FROM loja.pedidos WHERE categoria IS NOT NULL
    GROUP BY categoria
),
aluno AS (SELECT categoria, taxa_devolucao FROM chamados.devolucao_categoria),
n AS (
    SELECT (SELECT count(*) FROM aluno)                                   AS linhas,
           (SELECT count(DISTINCT categoria) FROM aluno)                  AS categorias,
           (SELECT count(*) FROM certo)                                   AS esperadas,
           (SELECT count(*) FROM certo c JOIN aluno a USING (categoria)
              WHERE a.taxa_devolucao IS DISTINCT FROM c.taxa)             AS erradas
)
SELECT v.ok, v.texto FROM n, LATERAL (VALUES
    (1, linhas = categorias AND linhas = esperadas,
        CASE WHEN linhas = categorias AND linhas = esperadas THEN 'uma linha por categoria'
             ELSE format('%s linhas para %s categorias (esperado %s): confira o grão', linhas, categorias, esperadas) END),
    (2, erradas = 0,
        CASE WHEN erradas = 0 THEN 'a taxa de cada categoria bate com a base'
             ELSE format('%s categoria(s) com taxa diferente da base: o pedido ainda é contado mais de uma vez', erradas) END)
) v(i, ok, texto) ORDER BY v.i;