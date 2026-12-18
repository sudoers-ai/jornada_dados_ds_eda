# -*- coding: utf-8 -*-
"""
Prova publica (sem solucao): confere que, com a base recem-carregada e NENHUM
achado gravado, nenhuma etapa da trilha aprova. Roda dentro do container jupyter.

Falha (exit 1) se alguma etapa passar sem nada ter sido feito.
"""
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga.banco import R, V, F, executar    # noqa: E402
from liga.conferir import conferiu          # noqa: E402

executar("DROP SCHEMA IF EXISTS achados CASCADE; CREATE SCHEMA achados;", mostrar=False)
if conferiu("todas"):
    print("%s❌ alguma etapa aprovou sem nada gravado.%s" % (R, F))
    raise SystemExit(1)
print("%s✅ sem solucao, nenhuma etapa aprova (como esperado).%s" % (V, F))
