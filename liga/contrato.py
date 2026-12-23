# -*- coding: utf-8 -*-
"""
O contrato da trilha de EDA: as etapas e, em cada uma, as respostas que a
conferencia espera do aluno.

Cada etapa tem a pasta do roteiro, o notebook e os campos. Cada campo diz o
TIPO da comparacao (como a sua resposta e conferida) e uma dica para o ❌:

    num      numero, conferido com uma tolerancia (tol)
    bool     verdadeiro/falso
    texto    um valor exato (sem diferenciar maiuscula de minuscula)
    conjunto uma lista separada por virgula, conferida como conjunto
    min      numero que precisa ser PELO MENOS o esperado

A resposta CERTA de cada campo nao fica aqui: ela e calculada dos dados em
liga/referencia.py. Aqui esta so o formato e a ajuda.
"""

ETAPAS = {
    1: {
        "folder": "01_da_pergunta_ao_indicador",
        "notebook": "01_da_pergunta_ao_indicador",
        "titulo": "Da pergunta ao indicador",
        "curto": "pergunta/indicador",
        "campos": {
            "taxa_devolucao_pct": {"tipo": "num", "tol": 0.3,
                "rotulo": "a taxa de devolução geral (%)",
                "dica": "é 100 * média de devolvido sobre todos os pedidos de loja.pedidos"},
            "taxa_recente_pct": {"tipo": "num", "tol": 0.6,
                "rotulo": "a taxa nos últimos 45 dias (%)",
                "dica": "mesmo cálculo, só com dt_venda >= 2026-07-18"},
            "taxa_anterior_pct": {"tipo": "num", "tol": 0.6,
                "rotulo": "a taxa no período anterior (%)",
                "dica": "mesmo cálculo, só com dt_venda < 2026-07-18"},
            "subiu": {"tipo": "bool",
                "rotulo": "a devolução subiu no período recente?",
                "dica": "compare a taxa recente com a anterior"},
        },
    },
    2: {
        "folder": "02_perfil_e_ausentes",
        "notebook": "02_perfil_e_ausentes",
        "titulo": "Perfil e ausentes",
        "curto": "perfil/ausentes",
        "campos": {
            "coluna_mais_ausente": {"tipo": "texto",
                "rotulo": "a coluna com ausência PLANTADA",
                "dica": "compare a tabela da seção 2.1 e descarte o que fica vazio por um motivo estrutural"},
            "pct_ausente": {"tipo": "num", "tol": 0.5,
                "rotulo": "quanto dessa coluna está ausente (%)",
                "dica": "a fração de linhas vazias na coluna, vezes 100"},
            "segmento": {"tipo": "texto",
                "rotulo": "o segmento que explica a ausência",
                "dica": "quebre o vazio por um atributo do pedido e veja onde ele se concentra: a ausência não é ao acaso"},
        },
    },
    3: {
        "folder": "03_distribuicoes_e_extremos",
        "notebook": "03_distribuicoes_e_extremos",
        "titulo": "Distribuições e extremos",
        "curto": "distrib./extremos",
        "campos": {
            "qtd_erros": {"tipo": "num", "tol": 0,
                "rotulo": "quantos valores impossíveis (erros a remover)",
                "dica": "valor_total <= 0, peso_kg <= 0 ou valor absurdo: são erros, não outliers"},
            "qtd_raros_legitimos": {"tipo": "num", "tol": 0,
                "rotulo": "quantos casos raros legítimos (a manter)",
                "dica": "pedidos caros de verdade (valor_total de 50.000 a 1.000.000): raros, mas reais"},
        },
    },
    4: {
        "folder": "04_relacoes",
        "notebook": "04_relacoes",
        "titulo": "Relações entre variáveis",
        "curto": "relações",
        "campos": {
            "corr_fraca": {"tipo": "bool",
                "rotulo": "a correlação linear valor×devolução é fraca?",
                "dica": "corr(valor_total, devolvido) fica perto de zero — e mesmo assim há relação"},
            "bin_menor_devolucao": {"tipo": "texto",
                "rotulo": "a faixa de valor que MENOS devolve",
                "dica": "faixas baixo (abaixo de 10.000), medio e alto (40.000 ou mais): compare a taxa de cada uma"},
        },
    },
    5: {
        "folder": "05_segmentos_e_cestas",
        "notebook": "05_segmentos_e_cestas",
        "titulo": "Segmentos e cestas",
        "curto": "segmentos",
        "campos": {
            "segmento_responsavel": {"tipo": "texto",
                "rotulo": "o segmento que explica a alta",
                "dica": "compare a taxa recente com a anterior grupo a grupo: um deles disparou"},
            "recorte": {"tipo": "texto",
                "rotulo": "a dimensão em que a alta se concentra",
                "dica": "quebre por categoria, canal, UF e transportadora: em qual a diferença salta? grave o nome da coluna"},
        },
    },
    6: {
        "folder": "06_hipoteses",
        "notebook": "06_hipoteses",
        "titulo": "As hipóteses",
        "curto": "hipóteses",
        "campos": {
            "variavel_candidata": {"tipo": "texto",
                "rotulo": "a principal variável candidata",
                "dica": "o nome da coluna que mais separou a devolução nas etapas anteriores"},
            "n_hipoteses": {"tipo": "min", "minimo": 3,
                "rotulo": "quantas hipóteses você registrou (mínimo 3)",
                "dica": "cada hipótese, sem repetir, precisa de «Dado: ... Recorte: ... Indicador: ...»"},
        },
    },
    7: {
        "folder": "07_vazamento",
        "notebook": "07_vazamento",
        "titulo": "Vazamento à vista",
        "curto": "vazamento",
        "campos": {
            "vazamentos": {"tipo": "conjunto",
                "rotulo": "as colunas que vazam o futuro",
                "dica": "quais não existiriam NA HORA da compra? separe por vírgula"},
        },
    },
    8: {
        "folder": "08_a_ia_sugeriu",
        "notebook": "08_a_ia_sugeriu",
        "titulo": "A IA sugeriu",
        "curto": "a IA sugeriu",
        "campos": {
            "ia_rejeitadas": {"tipo": "conjunto",
                "rotulo": "as sugestões da IA que os dados REJEITAM",
                "dica": "cheque cada sugestão de ia/sugestoes.md com número; separe os códigos por vírgula"},
        },
    },
    9: {
        "folder": "09_notebook_reproduzivel",
        "notebook": "09_notebook_reproduzivel",
        "titulo": "O notebook reproduzível",
        "curto": "reproduzível",
        "campos": {
            "conclusao_driver": {"tipo": "texto",
                "rotulo": "a conclusão: o que puxa a devolução",
                "dica": "é o segmento que você achou na etapa 5"},
            "taxa_devolucao_pct": {"tipo": "num", "tol": 0.3,
                "rotulo": "a taxa de devolução geral (%), igual à da etapa 1",
                "dica": "o mesmo número da etapa 1: a análise fecha consigo mesma"},
        },
    },
}

ULTIMA = max(ETAPAS)
