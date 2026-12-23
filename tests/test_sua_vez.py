# -*- coding: utf-8 -*-
"""
Cada etapa tem a sua celula «Sua vez» sem preencher. Roda sem Docker e sem
bibliotecas:

    python3 tests/test_sua_vez.py   (ou pytest)
"""
import glob
import json
import os
import re
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARCA = "# Sua vez"
VARIAVEL_DE = {"n_hipoteses": "hipoteses"}    # o campo que sai de outra variavel


def lacunas(n):
    caminho, = glob.glob(os.path.join(RAIZ, "notebooks", "%02d_*.ipynb" % n))
    with open(caminho, encoding="utf-8") as fh:
        fontes = ["".join(c["source"]) for c in json.load(fh)["cells"] if c["cell_type"] == "code"]
    return [f for f in fontes if f.startswith(MARCA)]


def test_toda_etapa_vem_sem_preencher():
    for n in range(1, 10):
        celulas = lacunas(n)
        assert len(celulas) == 1, "etapa %d: esperava uma celula «Sua vez»" % n
        chamada = celulas[0].split("registrar(%d," % n)
        assert len(chamada) == 2, "etapa %d: a «Sua vez» nao grava a resposta" % n
        campos = re.findall(r"\b(\w+)=", chamada[1])
        assert campos, "etapa %d: nenhum campo na resposta" % n
        for campo in campos:
            variavel = VARIAVEL_DE.get(campo, campo)
            assert re.search(r"^%s = (None|\[\])(\s|$)" % variavel, celulas[0], re.M), \
                "etapa %d: o campo %s ja vem preenchido" % (n, campo)


if __name__ == "__main__":
    try:
        test_toda_etapa_vem_sem_preencher()
    except AssertionError as e:
        print("❌ %s" % e)
        sys.exit(1)
    print("✅ as 9 etapas vêm sem preencher")
