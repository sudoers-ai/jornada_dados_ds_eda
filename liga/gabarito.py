# -*- coding: utf-8 -*-
"""Grava a resposta pronta de uma etapa:  make gabarito e=2"""
import sys

from liga import achados, referencia
from liga.banco import C, F, R, V
from liga.conferir import conferiu
from liga.contrato import ETAPAS


def aplicar(etapa):
    try:
        etapa = int(etapa)
    except (TypeError, ValueError):
        etapa = 0
    if etapa not in ETAPAS:
        print("%s❌ Não conheço a etapa '%s'.%s As da trilha vão de 1 a %d."
              % (R, etapa, F, max(ETAPAS)))
        return False
    esperado = referencia.referencia(etapa)
    campos = ETAPAS[etapa]["campos"]
    achados.registrar(etapa, **{c: esperado[c] for c in campos})
    print("%s✅ Resposta pronta gravada na etapa %d.%s" % (V, etapa, F))
    print("   %sEla serve para destravar; o aprendizado é chegar nela sozinho.%s" % (C, F))
    return conferiu(etapa, silencioso=False)


if __name__ == "__main__":
    raise SystemExit(0 if aplicar(sys.argv[1] if len(sys.argv) > 1 else "") else 1)
