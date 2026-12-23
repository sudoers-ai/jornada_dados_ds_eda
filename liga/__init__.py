# -*- coding: utf-8 -*-
"""
Ferramentas da disciplina. Nos notebooks:

    from liga import sql, registrar, conferir, progresso

    sql("SELECT ...")          -> um DataFrame com o resultado
    registrar(2, chave=valor)  -> grava a SUA resposta de uma etapa
    conferir(2)                -> confere a etapa com o que os dados dizem
    progresso()                -> o seu placar na trilha
"""
from liga.banco import executar, sql          # noqa: F401
from liga.achados import registrar            # noqa: F401
from liga.conferir import conferir            # noqa: F401
from liga.progresso import progresso          # noqa: F401
from liga.hipoteses import contar_hipoteses   # noqa: F401
