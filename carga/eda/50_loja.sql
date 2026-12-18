-- ==========================================================================
-- A base de analise que o cientista de dados RECEBE: schema loja.
--
-- Esta disciplina NAO re-modela o Data Warehouse: ela EXPLORA. O que o aluno
-- recebe e um extrato ja achatado (uma linha por pedido), com o rotulo de
-- devolucao ja maturado - o jeito como uma base de analise chega na vida real.
--
-- Tudo aqui e DETERMINISTICO: a base sai igual em qualquer maquina. O "acaso"
-- vem de uma funcao hash da propria chave do pedido (loja.u), nunca de random().
-- A foto e fixa em 2026-09-01, como no resto da Jornada.
--
-- As anomalias plantadas (ausencia por canal, erros de digitacao, relacao em
-- U, a alta concentrada num segmento) existem DE PROPOSITO: sao o que o aluno
-- precisa achar. Quem mantem o repositorio le aqui como foram plantadas; o
-- aluno nunca precisa deste arquivo.
-- ==========================================================================
DROP SCHEMA IF EXISTS loja CASCADE;
CREATE SCHEMA loja;

-- acaso reproduzivel: um numero em [0,1) que so depende do texto e do id.
-- Os 2 primeiros bytes do md5 dao 0..65535; dividido por 65536 vira [0,1).
CREATE FUNCTION loja.u(salt text, id integer) RETURNS double precision AS $$
  SELECT ((get_byte(decode(md5(salt || ':' || id::text), 'hex'), 0) * 256
         + get_byte(decode(md5(salt || ':' || id::text), 'hex'), 1))::double precision) / 65536.0;
$$ LANGUAGE sql IMMUTABLE;

-- --------------------------------------------------------------------------
-- 1) O extrato cru, montado a partir do DW (uma linha por pedido)
-- --------------------------------------------------------------------------
CREATE TABLE loja.pedidos AS
WITH cat AS (   -- categoria e peso do pedido (categoria do item de maior valor)
    SELECT f.id_pedido,
           (array_agg(pr.cat_desc ORDER BY f.valor_total DESC, pr.sk_produto))[1] AS categoria,
           sum(f.peso_gramas) AS peso_gramas_total
    FROM public.fato_pedidos f
    JOIN public.dim_produtos pr ON pr.sk_produto = f.sk_produto
    GROUP BY f.id_pedido
),
pgto AS (
    SELECT f.id_pedido, (array_agg(fp.forma ORDER BY f.sk_id))[1] AS forma_pagamento
    FROM public.fato_pedidos f
    JOIN public.dim_forma_pagamento fp ON fp.sk_forma_pagamento = f.sk_forma_pagamento
    GROUP BY f.id_pedido
),
ent AS (
    SELECT id_pedido,
           max(sk_transportadora) AS sk_transp,
           max(dias_atraso)       AS dias_atraso,
           max(peso_gramas)       AS peso_entrega
    FROM public.fato_entregas
    GROUP BY id_pedido
)
SELECT
    c.id_pedido,
    c.dt_criado::date                                             AS dt_venda,
    pe.id                                                         AS id_cliente,
    pe.uf,
    NULL::text                                                    AS canal,
    extract(year FROM age(DATE '2026-09-01', pe.dt_nasc))::int    AS idade,
    cat.categoria,
    tr.nome                                                       AS transportadora,
    pg.forma_pagamento,
    c.valor_total::numeric                                        AS valor_total,
    round(coalesce(ent.peso_entrega, cat.peso_gramas_total) / 1000.0, 2)::numeric(10,2) AS peso_kg,
    ent.dias_atraso,
    c.status_atual                                                AS status,
    false                                                         AS devolvido,
    NULL::date                                                    AS dt_devolucao,
    NULL::text                                                    AS motivo_devolucao
FROM public.fato_ciclo_pedido c
JOIN public.dim_pessoas pe       ON pe.sk_pessoa = c.sk_pessoa
LEFT JOIN cat                    ON cat.id_pedido = c.id_pedido
LEFT JOIN pgto pg                ON pg.id_pedido = c.id_pedido
LEFT JOIN ent                    ON ent.id_pedido = c.id_pedido
LEFT JOIN public.dim_transportadora tr ON tr.sk_transportadora = ent.sk_transp;

ALTER TABLE loja.pedidos ADD PRIMARY KEY (id_pedido);

-- --------------------------------------------------------------------------
-- 2) Canal de compra (sintetico, deterministico por pedido)
--    ~metade "app_novo", o resto web e loja fisica.
-- --------------------------------------------------------------------------
UPDATE loja.pedidos SET canal = CASE
    WHEN loja.u('canal', id_pedido) < 0.50 THEN 'app_novo'
    WHEN loja.u('canal', id_pedido) < 0.78 THEN 'web'
    ELSE 'loja_fisica'
END;

-- --------------------------------------------------------------------------
-- 3) PLANTIO 1 - ausencia com padrao (etapa 2)
--    A idade so nao foi coletada no "app_novo" (o app novo nao pedia a data de
--    nascimento). Metade das idades fica vazia, mas NAO ao acaso: a ausencia e
--    explicada pelo canal. E o padrao que o aluno tem que achar.
-- --------------------------------------------------------------------------
UPDATE loja.pedidos SET idade = NULL WHERE canal = 'app_novo';

-- --------------------------------------------------------------------------
-- 4) PLANTIO 2 - o rotulo de devolucao (etapas 1, 4 e 5)
--    Probabilidade de devolucao:
--      * em U pelo valor: pedidos muito baratos e muito caros devolvem mais
--        que os do meio (relacao NAO linear - etapa 4);
--      * com uma ALTA recente concentrada em Eletronicos nos ultimos 45 dias
--        (o segmento que explica a subida - etapa 5; e a subida geral - etapa 1).
--    Calculado sobre o valor LIMPO, antes de plantar os erros de digitacao.
-- --------------------------------------------------------------------------
UPDATE loja.pedidos SET devolvido = (
    loja.u('dev', id_pedido) < (
        CASE WHEN valor_total < 10000  THEN 0.14
             WHEN valor_total >= 40000 THEN 0.14
             ELSE 0.04 END
      + CASE WHEN dt_venda >= DATE '2026-07-18' AND categoria = 'Eletronicos' THEN 0.30 ELSE 0.0 END
    )
);

UPDATE loja.pedidos SET
    status           = CASE WHEN devolvido THEN 'devolvido' ELSE status END,
    dt_devolucao     = CASE WHEN devolvido THEN dt_venda + (7 + (loja.u('ddias', id_pedido) * 10)::int) ELSE NULL END,
    motivo_devolucao = CASE WHEN devolvido
                            THEN (ARRAY['defeito','arrependimento','produto errado','avaria no transporte'])
                                 [1 + (loja.u('mot', id_pedido) * 4)::int]
                            ELSE NULL END;

-- --------------------------------------------------------------------------
-- 5) PLANTIO 3 - erros de digitacao (etapa 3)
--    Alguns pedidos entraram com valor NEGATIVO e outros com peso ZERO: erros
--    de verdade, que precisam SAIR da analise. Diferente dos pedidos caros e
--    raros (moveis, eletronicos de alto valor), que sao legitimos e FICAM.
-- --------------------------------------------------------------------------
UPDATE loja.pedidos SET valor_total = -valor_total      WHERE loja.u('errval', id_pedido) < 0.0016;
UPDATE loja.pedidos SET valor_total = 9999999.99         WHERE loja.u('errhi', id_pedido) < 0.0009;
UPDATE loja.pedidos SET peso_kg = 0                      WHERE loja.u('errpeso', id_pedido) < 0.0012;

-- --------------------------------------------------------------------------
-- 6) Os itens de cada pedido (para a analise de cestas - etapa 5)
-- --------------------------------------------------------------------------
CREATE TABLE loja.itens AS
SELECT f.id_pedido,
       pr.cat_desc   AS categoria,
       pr.descricao  AS produto,
       f.qtde,
       f.valor_total
FROM public.fato_pedidos f
JOIN public.dim_produtos pr ON pr.sk_produto = f.sk_produto;

-- a base e so de leitura para o aluno; a conferencia confia nestas contagens.
