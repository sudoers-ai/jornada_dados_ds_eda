# -*- coding: utf-8 -*-
"""
Confere se a documentacao e os notebooks dizem a MESMA coisa.

Ferramenta de quem MANTEM o repositorio. Roda sem banco e sem Docker:

    python3 tests/conferir_docs.py

O que e conferido:
  1. todo link relativo e toda imagem citada nos .md e nos notebooks existe;
  2. todo `make <alvo>` citado existe no Makefile;
  3. todo `e=<etapa>` citado e uma etapa da trilha (0 a 9);
  4. os notebooks estao em dia com as fontes em scripts/notebooks/;
  5. os notebooks estao SEM saida: o aluno os recebe limpos;
  6. nenhum arquivo nem alvo do Makefile de gabarito (ele fica so no privado).
"""
import json
import os
import re
import sys
from urllib.parse import unquote

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V, R, F = "\033[92m", "\033[91m", "\033[0m"
erros = []
IGNORAR_PASTAS = {".git", "saida", "node_modules", ".ipynb_checkpoints"}


def ler(caminho):
    with open(os.path.join(RAIZ, caminho), encoding="utf-8") as fh:
        return fh.read()


def arquivos(ext):
    for raiz, pastas, nomes in os.walk(RAIZ):
        pastas[:] = [p for p in pastas if p not in IGNORAR_PASTAS]
        for n in nomes:
            if n.endswith(ext):
                yield os.path.relpath(os.path.join(raiz, n), RAIZ)


def textos():
    for md in arquivos(".md"):
        yield md, ler(md)
    for nb in arquivos(".ipynb"):
        cel = json.loads(ler(nb))["cells"]
        yield nb, "\n".join("".join(c["source"]) for c in cel if c["cell_type"] == "markdown")


# 1. links e imagens -------------------------------------------------------
n_links = 0
for arq, texto in textos():
    sem_codigo = re.sub(r"```.*?```", "", texto, flags=re.S)
    for alvo in re.findall(r"\]\(([^)\s]+)", sem_codigo):
        if re.match(r"(https?|mailto):", alvo) or alvo.startswith("#"):
            continue
        caminho = unquote(alvo.split("#")[0])
        destino = os.path.normpath(os.path.join(RAIZ, os.path.dirname(arq), caminho))
        n_links += 1
        if not os.path.exists(destino):
            erros.append("%s: link quebrado -> %s" % (arq, alvo))

# 2 e 3. comandos make e etapas -------------------------------------------
# os alvos de familia/momento (instalar, atualizar, restaurar-momento...) vem
# da peca comum liga.mk, incluida pelo Makefile: conte os dois.
_mk = ler("Makefile") + ("\n" + ler("liga.mk") if os.path.exists(os.path.join(RAIZ, "liga.mk")) else "")
alvos_make = set(re.findall(r"^([a-zA-Z0-9_-]+):", _mk, re.M))
n_trilha = len([p for p in os.listdir(os.path.join(RAIZ, "trilha")) if re.match(r"\d\d_", p)])
ETAPAS = {str(n) for n in range(0, n_trilha + 1)} | {"N"}
n_make = 0
for arq, texto in textos():
    for alvo, resto in re.findall(r"\bmake ([a-z][a-z0-9_-]*)([^\n`|]*)", texto):
        if alvo in ("command", "git"):
            continue
        n_make += 1
        if alvo not in alvos_make:
            erros.append("%s: `make %s` nao existe no Makefile" % (arq, alvo))
        for e in re.findall(r"\be=(\w+)", resto):
            if e not in ETAPAS:
                erros.append("%s: `make %s e=%s`: a trilha vai da etapa 0 a %d" % (arq, alvo, e, n_trilha))

# 4. notebooks em dia com as fontes ----------------------------------------
n_nb = 0
for fonte in sorted(arquivos(".txt")):
    if not fonte.startswith(os.path.join("scripts", "notebooks")):
        continue
    nb = os.path.join("notebooks", os.path.basename(fonte).replace(".txt", ".ipynb"))
    n_nb += 1
    if not os.path.exists(os.path.join(RAIZ, nb)):
        erros.append("%s: falta o notebook (rode scripts/gerar_notebooks.py)" % nb)
        continue
    md_fonte = [b.strip() for b in re.split(r"^=== \w+\n", ler(fonte), flags=re.M)[1:]]
    cel = ["".join(c["source"]).strip() for c in json.loads(ler(nb))["cells"]]
    for bloco in md_fonte:
        if bloco not in cel:
            erros.append("%s: desatualizado em relacao a %s (rode scripts/gerar_notebooks.py)" % (nb, fonte))
            break

# 5. notebooks sem saida ----------------------------------------------------
for nb in sorted(arquivos(".ipynb")):
    if not nb.startswith("notebooks" + os.sep):
        continue
    rodadas = [c for c in json.loads(ler(nb))["cells"]
               if c["cell_type"] == "code" and (c.get("execution_count") or c.get("outputs"))]
    if rodadas:
        erros.append("%s: tem %d celula(s) com saida. O aluno recebe os notebooks limpos: "
                     "git checkout %s (ou rode scripts/gerar_notebooks.py)" % (nb, len(rodadas), nb))

# gabarito: a resposta das etapas fica so no repositorio privado ------------
for raiz, pastas, nomes in os.walk(RAIZ):
    pastas[:] = [p for p in pastas if p not in (".git", "saida", "__pycache__", ".ipynb_checkpoints")]
    for n in pastas + nomes:
        if n.lower().startswith("gabarito"):
            erros.append("%s: gabarito no repositorio publico (ele fica so no privado)"
                         % os.path.relpath(os.path.join(raiz, n), RAIZ))
for mk in ("Makefile", "liga.mk"):
    if os.path.exists(os.path.join(RAIZ, mk)):
        with open(os.path.join(RAIZ, mk), encoding="utf-8") as fh:
            if re.search(r"^gabarito[a-zA-Z0-9_-]*:", fh.read(), re.M):
                erros.append("%s: o alvo make gabarito voltou (o gabarito fica so no privado)" % mk)

print("links: %d   comandos make: %d   notebooks: %d" % (n_links, n_make, n_nb))
if erros:
    for e in erros:
        print("%s❌%s %s" % (R, F, e))
    print("%s%d problema(s).%s" % (R, len(erros), F))
    sys.exit(1)
print("%s✅ Documentação e notebooks consistentes.%s" % (V, F))
