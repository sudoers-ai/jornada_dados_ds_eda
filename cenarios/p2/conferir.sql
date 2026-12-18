-- objeto: chamados.ticket_tipico
WITH certo AS (
    SELECT categoria,
           round(percentile_cont(0.5) WITHIN GROUP (ORDER BY valor_total)::numeric, 2) AS ticket
    FROM loja.pedidos
    WHERE categoria IS NOT NULL AND valor_total > 0 AND valor_total <= 1000000
    GROUP BY categoria
),
aluno AS (SELECT categoria, ticket FROM chamados.ticket_tipico),
n AS (
    SELECT (SELECT count(*) FROM aluno)                               AS linhas,
           (SELECT count(*) FROM certo)                               AS esperadas,
           (SELECT count(*) FROM certo c JOIN aluno a USING (categoria)
              WHERE a.ticket IS DISTINCT FROM c.ticket)               AS erradas,
           (SELECT categoria FROM certo c JOIN aluno a USING (categoria)
              WHERE a.ticket IS DISTINCT FROM c.ticket ORDER BY categoria LIMIT 1) AS ex
)
SELECT v.ok, v.texto FROM n, LATERAL (VALUES
    (1, linhas = esperadas,
        CASE WHEN linhas = esperadas THEN 'uma linha por categoria'
             ELSE format('%s linhas (esperado %s)', linhas, esperadas) END),
    (2, erradas = 0,
        CASE WHEN erradas = 0 THEN 'o ticket típico de cada categoria não se deixa puxar pelos poucos pedidos caros'
             ELSE format('%s categoria(s) com ticket diferente do típico (ex.: %s): um punhado de pedidos caros está puxando a conta', erradas, ex) END)
) v(i, ok, texto) ORDER BY v.i;
