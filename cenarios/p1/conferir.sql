-- objeto: chamados.vendas_eletronicos
WITH certo AS (
    SELECT date_trunc('month', dt_venda)::date AS mes, count(*) AS vendas
    FROM loja.pedidos WHERE categoria = 'Eletronicos' GROUP BY 1
),
aluno AS (SELECT mes::date AS mes, vendas::int AS vendas FROM chamados.vendas_eletronicos),
n AS (
    SELECT (SELECT count(*) FROM aluno)                               AS linhas,
           (SELECT count(*) FROM certo)                               AS esperadas,
           (SELECT count(*) FROM certo c JOIN aluno a USING (mes)
              WHERE a.vendas IS DISTINCT FROM c.vendas)               AS erradas,
           (SELECT to_char(c.mes, 'MM/YYYY') FROM certo c JOIN aluno a USING (mes)
              WHERE a.vendas IS DISTINCT FROM c.vendas ORDER BY c.mes LIMIT 1) AS ex
)
SELECT v.ok, v.texto FROM n, LATERAL (VALUES
    (1, linhas = esperadas,
        CASE WHEN linhas = esperadas THEN 'uma linha por mês'
             ELSE format('%s linhas (esperado %s): confira os meses', linhas, esperadas) END),
    (2, erradas = 0,
        CASE WHEN erradas = 0 THEN 'cada mês mostra a venda que de fato aconteceu'
             ELSE format('%s mês(es) não batem com a venda do mês (ex.: %s): algo está deixando pedidos de fora da conta', erradas, ex) END)
) v(i, ok, texto) ORDER BY v.i;
