# -*- coding: utf-8 -*-
"""
Prova publica (sem solucao): com a base recem-carregada, roda os notebooks como o
aluno os recebe, sem preencher nada, e confere que nenhuma etapa da trilha aprova.
Roda dentro do container jupyter.

Falha (exit 1) se alguma etapa passar ou se algum notebook der erro.
"""
import glob
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga.banco import R, V, F, executar    # noqa: E402
from liga.conferir import conferiu          # noqa: E402
from liga.contrato import ETAPAS            # noqa: E402
from testar_trilha import rodar             # noqa: E402

executar("DROP SCHEMA IF EXISTS achados CASCADE; CREATE SCHEMA achados;", mostrar=False)
quebrados = [os.path.basename(c) for c in sorted(glob.glob(os.path.join(RAIZ, "notebooks", "*.ipynb")))
             if not rodar(c, False)]
passaram = [e for e in ETAPAS if conferiu(e)]
if passaram:
    print("%s❌ etapa(s) %s aprovaram sem o aluno preencher.%s" % (R, passaram, F))
if quebrados:
    print("%s❌ notebook(s) com erro sem preencher: %s%s" % (R, ", ".join(quebrados), F))
if passaram or quebrados:
    raise SystemExit(1)
print("%s✅ sem solucao, nenhuma etapa aprova (como esperado).%s" % (V, F))
