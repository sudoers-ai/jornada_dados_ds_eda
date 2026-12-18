#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
conferir_momento.py - confere que o MOMENTO congelado, montado em /momento
pela imagem liga-dados, esta integro (cada arquivo bate com o sha256 gravado
em MOMENTO.json). A base do curso e carregada deste momento; se os bytes
batem, os numeros do curso sao os do momento.

Roda no jupyter: python scripts/conferir_momento.py
So imprime o nome do item e OK/X - nunca conteudo de dado.
"""
import hashlib
import json
import os
import sys


def sha256(caminho):
    h = hashlib.sha256()
    with open(caminho, "rb") as f:
        for bloco in iter(lambda: f.read(65536), b""):
            h.update(bloco)
    return h.hexdigest()


def main():
    base = os.getenv("LIGA_MOMENTO_DIR", "/momento")
    nome = os.getenv("MOMENTO", "")
    mom = os.path.join(base, nome) if nome else base
    manifesto = os.path.join(mom, "MOMENTO.json")
    if not os.path.isfile(manifesto):
        print("  X momento nao montado em %s (make subir?)" % mom)
        return 1
    with open(manifesto, encoding="utf-8") as f:
        meta = json.load(f)
    problemas = 0
    for rel, info in sorted(meta.get("arquivos", {}).items()):
        alvo = os.path.join(mom, rel)
        if not os.path.isfile(alvo):
            print("  X falta %s" % rel)
            problemas += 1
            continue
        if sha256(alvo) != info["sha256"]:
            print("  X alterado %s" % rel)
            problemas += 1
    if problemas:
        print("conferir_momento: REPROVADO (%d)" % problemas)
        return 1
    print("  OK momento %s integro (%d arquivos)" % (meta.get("nome", nome),
                                                      len(meta.get("arquivos", {}))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
