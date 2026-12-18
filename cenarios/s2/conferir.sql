-- objeto: chamados.cliente_devolucao
WITH certo AS (
    SELECT id_cliente, count(*) AS pedidos, round(100.0 * avg((devolvido)::int), 1) AS taxa
    FROM loja.pedidos GROUP BY id_cliente
),
aluno AS (
    SELECT id_cliente, pedidos::int AS pedidos, taxa_devolucao::numeric AS taxa, confiavel::boolean AS confiavel
    FROM chamados.cliente_devolucao
),
n AS (
    SELECT (SELECT count(*) FROM certo)  AS esperadas,
           (SELECT count(*) FROM aluno)  AS linhas,
           (SELECT count(*) FROM certo c JOIN aluno a USING (id_cliente)
              WHERE a.pedidos IS DISTINCT FROM c.pedidos OR a.taxa IS DISTINCT FROM c.taxa) AS erradas,
           (SELECT count(*) FROM aluno WHERE confiavel)         AS n_conf,
           (SELECT count(*) FROM aluno WHERE NOT confiavel)     AS n_nconf,
           (SELECT max(pedidos) FROM aluno WHERE NOT confiavel) AS max_fora,
           (SELECT min(pedidos) FROM aluno WHERE confiavel)     AS min_dentro
)
SELECT v.ok, v.texto FROM n, LATERAL (VALUES
    (1, linhas = esperadas AND erradas = 0,
        CASE WHEN linhas = esperadas AND erradas = 0 THEN format('a view tem os %s clientes, com pedidos e taxa certos', esperadas)
             ELSE format('a base dos clientes não bate: %s linhas (esperadas %s), %s com número errado', linhas, esperadas, erradas) END),
    (2, n_conf > 0 AND n_nconf > 0 AND max_fora < min_dentro AND min_dentro BETWEEN 6 AND 18,
        CASE WHEN n_conf > 0 AND n_nconf > 0 AND max_fora < min_dentro AND min_dentro BETWEEN 6 AND 18
             THEN format('você confia só nos clientes com base suficiente (a partir de %s pedidos)', min_dentro)
             ELSE 'marque como confiável só quem tem base suficiente: um corte único de pedidos (entre 6 e 18), deixando os clientes de poucos pedidos de fora' END)
) v(i, ok, texto) ORDER BY v.i;
