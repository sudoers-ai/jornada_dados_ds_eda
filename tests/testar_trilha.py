# -*- coding: utf-8 -*-
"""
Executa os notebooks da trilha, em ordem, do jeito que o aluno faria.

Ferramenta de quem MANTEM o repositorio:

    make testar-trilha                        (apaga os achados e roda tudo)
    make testar-trilha args=--salvar          (grava os notebooks executados em saida/)
    make testar-trilha args="--notebook 03"   (roda SO o notebook 03, sem apagar nada)

Os notebooks originais NAO sao alterados (o aluno os recebe sem saida).
Falha se qualquer celula der erro ou se alguma conferencia nao fechar.
"""
import glob
import os
import sys
import time

import nbformat
from nbconvert.preprocessors import ExecutePreprocessor

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga.banco import C, F, R, V, executar        # noqa: E402
from liga.conferir import conferiu                 # noqa: E402


def rodar(caminho, salvar):
    nome = os.path.basename(caminho)
    inicio = time.time()
    nb = nbformat.read(caminho, as_version=4)
    ep = ExecutePreprocessor(timeout=600, kernel_name="python3")
    try:
        ep.preprocess(nb, {"metadata": {"path": os.path.join(RAIZ, "notebooks")}})
    except Exception as e:                      # noqa: BLE001
        print("%s❌ %s quebrou:%s\n%s" % (R, nome, F, str(e)[-1500:]))
        return False
    print("  %s✅%s %-34s %s(%.0fs)%s" % (V, F, nome, C, time.time() - inicio, F))
    if salvar:
        os.makedirs(os.path.join(RAIZ, "saida"), exist_ok=True)
        nbformat.write(nb, os.path.join(RAIZ, "saida", nome))
    return True


def main():
    salvar = "--salvar" in sys.argv

    if "--notebook" in sys.argv:
        prefixo = sys.argv[sys.argv.index("--notebook") + 1:][:1]
        achei = sorted(glob.glob(os.path.join(RAIZ, "notebooks", "%s*.ipynb" % (prefixo[0] if prefixo else "?"))))
        if len(achei) != 1:
            print("uso: make testar-trilha args=\"--notebook 03\"   (o número do notebook, de 01 a 09)")
            return 2
        return 0 if rodar(achei[0], salvar) else 1

    print("Limpando os seus achados (schema achados)...")
    executar("DROP SCHEMA IF EXISTS achados CASCADE; CREATE SCHEMA achados;", mostrar=False)
    for caminho in sorted(glob.glob(os.path.join(RAIZ, "notebooks", "*.ipynb"))):
        if not rodar(caminho, salvar):
            return 1
    print()
    ok = conferiu("todas")
    print(("%s✅ Trilha executada e todas as etapas conferidas.%s" if ok
           else "%s❌ Alguma etapa não conferiu.%s") % (V if ok else R, F))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
