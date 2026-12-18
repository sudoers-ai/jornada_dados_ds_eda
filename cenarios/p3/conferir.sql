-- objeto: chamados.devolucao_por_valor
WITH certo AS (
    SELECT CASE WHEN valor_total < 10000 THEN 'baixo'
                WHEN valor_total >= 40000 THEN 'alto' ELSE 'medio' END AS faixa,
           count(*)                                AS pedidos,
           round(100.0 * avg((devolvido)::int), 1) AS taxa
    FROM loja.pedidos WHERE valor_total > 0 AND valor_total <= 1000000
    GROUP BY 1
),
aluno AS (SELECT faixa, pedidos::int AS pedidos, taxa_devolucao::numeric AS taxa FROM chamados.devolucao_por_valor),
n AS (
    SELECT (SELECT count(*) FROM aluno)  AS linhas,
           (SELECT count(*) FROM certo)  AS esperadas,
           (SELECT count(*) FROM certo c JOIN aluno a ON a.pedidos = c.pedidos AND a.taxa = c.taxa) AS batem,
           (SELECT taxa FROM certo ORDER BY pedidos DESC LIMIT 1) AS taxa_maior_faixa,
           (SELECT min(taxa) FROM certo) AS menor_taxa
)
SELECT v.ok, v.texto FROM n, LATERAL (VALUES
    (1, linhas = esperadas AND batem = esperadas,
        CASE WHEN linhas = esperadas AND batem = esperadas THEN 'três faixas de valor, com os números certos'
             ELSE format('%s faixa(s) batem de %s esperadas: separe o valor em baixo, médio e alto (não em duas metades)', batem, esperadas) END),
    (2, taxa_maior_faixa = menor_taxa,
        CASE WHEN taxa_maior_faixa = menor_taxa THEN 'a relação é em U: o miolo (a maior faixa) é o que menos devolve, e as pontas, as que mais devolvem'
             ELSE 'duas faixas escondem a relação: o meio devolve menos que as pontas — não é "quanto mais barato, mais devolve"' END)
) v(i, ok, texto) ORDER BY v.i;
