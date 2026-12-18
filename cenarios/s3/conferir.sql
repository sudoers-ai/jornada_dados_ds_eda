-- objeto: chamados.faturamento_mensal
WITH foto AS (SELECT date_trunc('month', max(dt_venda))::date AS mes_foto FROM loja.pedidos),
certo AS (
    SELECT date_trunc('month', dt_venda)::date AS mes, round(sum(valor_total), 2) AS faturamento
    FROM loja.pedidos WHERE valor_total > 0 AND valor_total <= 1000000
    GROUP BY 1
),
aluno AS (SELECT mes::date AS mes, faturamento::numeric AS faturamento, completo::boolean AS completo
          FROM chamados.faturamento_mensal),
n AS (
    SELECT (SELECT count(*) FROM certo)  AS esperadas,
           (SELECT count(*) FROM aluno)  AS linhas,
           (SELECT count(*) FROM certo c JOIN aluno a USING (mes)
              WHERE a.faturamento IS DISTINCT FROM c.faturamento) AS erradas,
           (SELECT count(*) FROM aluno, foto
              WHERE completo <> (mes < foto.mes_foto))             AS flag_errada,
           (SELECT completo FROM aluno, foto WHERE mes = foto.mes_foto) AS foto_completo
)
SELECT v.ok, v.texto FROM n, LATERAL (VALUES
    (1, linhas = esperadas AND erradas = 0,
        CASE WHEN linhas = esperadas AND erradas = 0 THEN format('o painel tem os %s meses, com o faturamento certo', esperadas)
             ELSE format('o painel não bate: %s linhas (esperadas %s), %s com faturamento errado', linhas, esperadas, erradas) END),
    (2, flag_errada = 0 AND foto_completo IS NOT DISTINCT FROM false,
        CASE WHEN flag_errada = 0 AND foto_completo IS NOT DISTINCT FROM false
             THEN 'só os meses que já fecharam estão marcados como completos; o mês da foto, que só tem o primeiro dia, não'
             ELSE 'marque como completo só os meses já fechados: o mês da foto (o último, que ainda não terminou) tem que ficar incompleto' END)
) v(i, ok, texto) ORDER BY v.i;
