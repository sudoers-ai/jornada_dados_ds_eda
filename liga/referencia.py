# -*- coding: utf-8 -*-
"""
A verdade dos dados: o que a analise correta encontra na base loja.

A conferencia (liga/conferir.py) compara a SUA resposta gravada com o que
estas funcoes calculam da propria base. Como a base e deterministica, a resposta certa e
sempre a mesma - mas ela e CALCULADA dos dados, nunca uma constante solta.

Algumas respostas que sao uma decisao (um nome de coluna, uma lista) ficam aqui
so como resumo (sha256), para nao aparecerem escritas no curso. Um resumo confere
a resposta; quem resolve a etapa a encontra nos dados.
"""
from liga.banco import valor

FOTO = "2026-09-01"          # o "hoje" da base (fixo em toda a Jornada)
RECORTE = "2026-07-18"       # inicio do periodo recente (os ultimos 45 dias)

# resumos das decisoes (nomes em minusculas; as listas, em ordem alfabetica)
COLUNA_PLANTADA = "sha256:0534f7243b91de62345c5f82646276516158b90469561ac3bfe364eb423ffc88"
COLUNA_DO_RECORTE = "sha256:01da6a6ca507b49848407f30d265926a2ed863d3327efa142368d8fc0780193a"
# etapa 7: valem as duas listas, com e sem a transportadora (definida no despacho)
VAZAMENTOS = ("sha256:4c6cbbca87b3c57de42bbb5f85129a246c29e97923cc37f2a866cfec7e3192a8",
              "sha256:16e7041170b7b51ce79079553d0848b617298ffacfc2ad6186f76905f75c333e")
IA_REJEITADAS = "sha256:538a2125162ce9bcb9c20baaf6f4e57b1320e1180865d917671c4c7a43cd6bd3"   # etapa 8


def _num(consulta):
    return float(valor(consulta))


def etapa1():
    total = _num("SELECT round(100.0*avg((devolvido)::int), 1) FROM loja.pedidos")
    rec = _num("SELECT round(100.0*avg((devolvido)::int), 1) FROM loja.pedidos WHERE dt_venda >= DATE '%s'" % RECORTE)
    ant = _num("SELECT round(100.0*avg((devolvido)::int), 1) FROM loja.pedidos WHERE dt_venda < DATE '%s'" % RECORTE)
    return {"taxa_devolucao_pct": total, "taxa_recente_pct": rec,
            "taxa_anterior_pct": ant, "subiu": rec > ant}


def etapa2():
    pct = _num("SELECT round(100.0*avg((idade IS NULL)::int), 1) FROM loja.pedidos")
    seg = valor("SELECT canal FROM loja.pedidos GROUP BY canal "
                "ORDER BY avg((idade IS NULL)::int) DESC, canal LIMIT 1")
    return {"coluna_mais_ausente": COLUNA_PLANTADA, "pct_ausente": pct, "segmento": seg}


def etapa3():
    erros = int(valor("SELECT count(*) FROM loja.pedidos "
                      "WHERE valor_total <= 0 OR peso_kg <= 0 OR valor_total > 1000000"))
    raros = int(valor("SELECT count(*) FROM loja.pedidos "
                      "WHERE valor_total >= 50000 AND valor_total <= 1000000"))
    return {"qtd_erros": erros, "qtd_raros_legitimos": raros}


def etapa4():
    corr = abs(_num("SELECT round(corr(valor_total, (devolvido)::int)::numeric, 3) "
                    "FROM loja.pedidos WHERE valor_total > 0 AND valor_total <= 1000000"))
    bin_menor = valor("""
        SELECT faixa FROM (
            SELECT CASE WHEN valor_total < 10000 THEN 'baixo'
                        WHEN valor_total >= 40000 THEN 'alto' ELSE 'medio' END AS faixa,
                   avg((devolvido)::int) AS taxa
            FROM loja.pedidos
            WHERE valor_total > 0 AND valor_total <= 1000000
            GROUP BY 1) x
        ORDER BY taxa ASC, faixa LIMIT 1""")
    return {"corr_fraca": corr < 0.08, "bin_menor_devolucao": bin_menor}


def etapa5():
    seg = valor("""
        SELECT categoria FROM (
            SELECT categoria,
                   avg((devolvido)::int) FILTER (WHERE dt_venda >= DATE '%s') AS r_rec,
                   avg((devolvido)::int) FILTER (WHERE dt_venda <  DATE '%s') AS r_ant
            FROM loja.pedidos WHERE categoria IS NOT NULL
            GROUP BY categoria) x
        ORDER BY (coalesce(r_rec,0) - coalesce(r_ant,0)) DESC, categoria LIMIT 1""" % (RECORTE, RECORTE))
    return {"segmento_responsavel": seg, "recorte": COLUNA_DO_RECORTE}


def etapa6():
    return {"variavel_candidata": COLUNA_DO_RECORTE, "n_hipoteses": 3}


def etapa7():
    return {"vazamentos": VAZAMENTOS}


def etapa8():
    return {"ia_rejeitadas": IA_REJEITADAS}


def etapa9():
    return {"conclusao_driver": etapa5()["segmento_responsavel"],
            "taxa_devolucao_pct": etapa1()["taxa_devolucao_pct"]}


FUNCOES = {1: etapa1, 2: etapa2, 3: etapa3, 4: etapa4, 5: etapa5,
           6: etapa6, 7: etapa7, 8: etapa8, 9: etapa9}


def referencia(etapa):
    """O que a analise certa encontra na etapa (um dict chave -> valor)."""
    return FUNCOES[int(etapa)]()
