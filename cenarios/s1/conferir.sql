-- objeto: chamados.motor_da_alta
WITH base AS (
    SELECT (devolvido)::int                AS dev,
           (dt_venda >= DATE '2026-07-18') AS recente,
           canal, transportadora, categoria
    FROM loja.pedidos
),
dims AS (
    SELECT 'canal'          AS dimensao, canal          AS grupo, dev, recente FROM base WHERE canal IS NOT NULL
    UNION ALL
    SELECT 'transportadora', transportadora, dev, recente FROM base WHERE transportadora IS NOT NULL
    UNION ALL
    SELECT 'categoria',      categoria,      dev, recente FROM base WHERE categoria IS NOT NULL
),
certo AS (
    SELECT dimensao, grupo,
           round(100.0 * avg(dev) FILTER (WHERE NOT recente), 1) AS antes,
           round(100.0 * avg(dev) FILTER (WHERE recente), 1)     AS depois,
           round(100.0 * avg(dev) FILTER (WHERE recente)
               - 100.0 * avg(dev) FILTER (WHERE NOT recente), 1) AS variacao
    FROM dims GROUP BY dimensao, grupo
),
aluno AS (
    SELECT dimensao, grupo, antes::numeric AS antes, depois::numeric AS depois, variacao::numeric AS variacao
    FROM chamados.motor_da_alta
),
n AS (
    SELECT (SELECT count(*) FROM aluno)  AS linhas,
           (SELECT count(*) FROM certo)  AS esperadas,
           (SELECT count(*) FROM certo c JOIN aluno a USING (dimensao, grupo)
              WHERE a.antes IS DISTINCT FROM c.antes
                 OR a.depois IS DISTINCT FROM c.depois
                 OR a.variacao IS DISTINCT FROM c.variacao)            AS erradas,
           (SELECT dimensao FROM aluno ORDER BY variacao DESC NULLS LAST, dimensao, grupo LIMIT 1) AS top_dim_aluno,
           (SELECT grupo    FROM aluno ORDER BY variacao DESC NULLS LAST, dimensao, grupo LIMIT 1) AS top_grp_aluno,
           (SELECT grupo    FROM certo ORDER BY variacao DESC, dimensao, grupo LIMIT 1)            AS top_grp
)
SELECT v.ok, v.texto FROM n, LATERAL (VALUES
    (1, linhas = esperadas,
        CASE WHEN linhas = esperadas THEN 'a view cobre os três suspeitos (canal, transportadora e categoria), um grupo por linha'
             ELSE format('a view tem %s linhas (esperadas %s): cubra canal, transportadora e categoria, um grupo por linha', linhas, esperadas) END),
    (2, erradas = 0,
        CASE WHEN erradas = 0 THEN 'antes e depois comparam os dois períodos de forma justa, grupo a grupo'
             ELSE format('%s grupo(s) com antes/depois/variação fora do esperado: o seu indicador não é comparável entre grupos de tamanhos diferentes', erradas) END),
    (3, top_dim_aluno = 'categoria' AND top_grp_aluno = top_grp,
        CASE WHEN top_dim_aluno = 'categoria' AND top_grp_aluno = top_grp
             THEN format('o que mais puxou a alta foi %s (uma categoria), não a transportadora nem o app', top_grp)
             ELSE format('na sua view a maior alta é %s/%s; refaça a conta: o motor da alta é uma categoria', top_dim_aluno, top_grp_aluno) END)
) v(i, ok, texto) ORDER BY v.i;
