# -*- coding: utf-8 -*-
"""
Executa os notebooks da trilha, em ordem, do jeito que o aluno faria.

Sem a solucao, os notebooks rodam como o aluno os recebe: nenhuma celula pode dar
erro e todas as etapas tem de REPROVAR (cada «Sua vez» vem sem preencher). Com a
solucao copiada por cima do clone (make testar-com-solucao), as celulas «Sua vez»
sao preenchidas antes de rodar e todas as etapas tem de passar.

Ferramenta de quem MANTEM o repositorio:

    make testar-trilha                        (apaga os achados e roda tudo)
    make testar-trilha args=--salvar          (grava os notebooks executados em saida/)
    make testar-trilha args="--notebook 03"   (roda SO o notebook 03, sem apagar nada)

Os notebooks originais NAO sao alterados (o aluno os recebe sem saida).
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
from liga.contrato import ETAPAS                   # noqa: E402


MARCA = "# Sua vez"       # a primeira linha de toda celula que o aluno preenche


def solucao():
    """As celulas «Sua vez» preenchidas; so existem com a solucao copiada no clone."""
    try:
        from liga.gabarito import CELULAS
    except ImportError:
        return None
    return CELULAS


def preencher(nb, trocas):
    """Aplica em cada celula «Sua vez», na ordem, os pares (como vem, resolvido)."""
    lacunas = [c for c in nb.cells if c.cell_type == "code" and c.source.startswith(MARCA)]
    assert len(lacunas) == len(trocas), "esperava %d celulas «Sua vez», achei %d" % (len(trocas), len(lacunas))
    for celula, pares in zip(lacunas, trocas):
        for antes, depois in pares:
            assert antes in celula.source, "a solucao nao casa com a celula: %s" % antes
            celula.source = celula.source.replace(antes, depois)


def rodar(caminho, salvar, celulas=None):
    nome = os.path.basename(caminho)
    inicio = time.time()
    nb = nbformat.read(caminho, as_version=4)
    if celulas:
        preencher(nb, celulas[int(nome[:2])])
    ep = ExecutePreprocessor(timeout=600, kernel_name="python3")
    try:
        ep.preprocess(nb, {"metadata": {"path": os.path.join(RAIZ, "notebooks")}})
    except Exception as e:                      # noqa: BLE001
        print("%s❌ %s quebrou:%s\n%s" % (R, nome, F, str(e)[-1500:]))
        return False
    print("  %s✅%s %-34s %s(%.0fs)%s" % (V, F, nome, C, time.time() - inicio, F))
    if salvar and not celulas:
        os.makedirs(os.path.join(RAIZ, "saida"), exist_ok=True)
        nbformat.write(nb, os.path.join(RAIZ, "saida", nome))
    return True


def main():
    salvar = "--salvar" in sys.argv
    celulas = solucao()
    # o make testar-com-solucao passa --com-solucao: sem as celulas, a prova nao vale
    if "--com-solucao" in sys.argv and not celulas:
        print("%s❌ a solucao nao esta no clone (liga/gabarito.py sem CELULAS): nada foi conferido.%s" % (R, F))
        return 1

    if "--notebook" in sys.argv:
        prefixo = sys.argv[sys.argv.index("--notebook") + 1:][:1]
        achei = sorted(glob.glob(os.path.join(RAIZ, "notebooks", "%s*.ipynb" % (prefixo[0] if prefixo else "?"))))
        if len(achei) != 1:
            print("uso: make testar-trilha args=\"--notebook 03\"   (o número do notebook, de 01 a 09)")
            return 2
        return 0 if rodar(achei[0], salvar, celulas) else 1

    print("Limpando os seus achados (schema achados)...")
    executar("DROP SCHEMA IF EXISTS achados CASCADE; CREATE SCHEMA achados;", mostrar=False)
    for caminho in sorted(glob.glob(os.path.join(RAIZ, "notebooks", "*.ipynb"))):
        if not rodar(caminho, salvar, celulas):
            return 1
    print()
    if not celulas:
        passaram = [e for e in ETAPAS if conferiu(e)]
        if passaram:
            print("%s❌ etapa(s) %s passaram sem o aluno preencher.%s" % (R, passaram, F))
            return 1
        print("%s✅ Notebooks rodam como vêm e nenhuma etapa aprova sem preencher.%s" % (V, F))
        return 0
    ok = all([conferiu(e) for e in ETAPAS])
    print(("%s✅ Trilha executada e todas as etapas conferidas.%s" if ok
           else "%s❌ Alguma etapa não conferiu.%s") % (V if ok else R, F))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
