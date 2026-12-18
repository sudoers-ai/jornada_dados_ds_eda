-- objeto: chamados.ticket_medio
WITH certo AS (
    SELECT categoria, round(avg(valor_total), 2) AS ticket
    FROM loja.pedidos
    WHERE categoria IS NOT NULL
      AND valor_total > 0 AND valor_total <= 1000000
    GROUP BY categoria
),
aluno AS (SELECT categoria, ticket_medio FROM chamados.ticket_medio),
n AS (
    SELECT (SELECT count(*) FROM aluno)                               AS linhas,
           (SELECT count(*) FROM certo)                               AS esperadas,
           (SELECT count(*) FROM certo c JOIN aluno a USING (categoria)
              WHERE a.ticket_medio IS DISTINCT FROM c.ticket)         AS erradas,
           (SELECT count(*) FROM aluno WHERE ticket_medio <= 0)       AS negativas
)
SELECT v.ok, v.texto FROM n, LATERAL (VALUES
    (1, linhas = esperadas,
        CASE WHEN linhas = esperadas THEN 'uma linha por categoria'
             ELSE format('%s linhas (esperado %s)', linhas, esperadas) END),
    (2, negativas = 0,
        CASE WHEN negativas = 0 THEN 'nenhum ticket médio negativo ou zero'
             ELSE format('%s categoria(s) ainda com ticket <= 0: os valores impossíveis não foram removidos', negativas) END),
    (3, erradas = 0,
        CASE WHEN erradas = 0 THEN 'o ticket médio de cada categoria ignora os valores impossíveis'
             ELSE format('%s categoria(s) com ticket diferente do esperado: filtre valor_total > 0 e <= 1000000', erradas) END)
) v(i, ok, texto) ORDER BY v.i;