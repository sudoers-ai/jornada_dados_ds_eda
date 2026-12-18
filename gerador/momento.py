# -*- coding: utf-8 -*-
"""
Carrega o universo canonico a partir do MOMENTO congelado da Liga.

Em vez de regerar o universo (gerador/liga_sudoers_gen.py), le os arquivos
congelados do momento (os CSV de universo/*.csv entregues pela imagem
ghcr.io/sudoers-ai/liga-dados:<MOMENTO> no volume /momento) e remonta o mesmo
objeto Universo. Como o gerador do momento e byte a byte o mesmo do curso
(md5 c3dfeabc), o universo remontado e identico ao de gerar_universo(): os
numeros do curso nao mudam. A diferenca e a FONTE: agora o dado vem do momento,
nao de uma nova geracao.

As extensoes do curso (gerador/ruido_ds.py e gerador/extensao_modelagem.py)
continuam rodando por cima deste universo, exatamente como antes.
"""
from __future__ import annotations

import csv
import json
import os

from gerador.liga_sudoers_gen import SEMENTE, Universo


def _b(v: str) -> bool:
    return v == "t" or v == "true" or v == "True"


def _n(v: str):
    return None if v == "" else v


def _iso(v: str) -> str:
    # o COPY do Postgres grava "YYYY-MM-DD HH:MM:SS"; o gerador usa isoformat
    # ("...THH:MM:SS"). Normaliza para o mesmo texto do gerador.
    return v.replace(" ", "T", 1) if v else v


def dir_do_momento(base: str | None = None, nome: str | None = None) -> str:
    """Pasta universo/ do momento. Usa LIGA_MOMENTO_DIR e MOMENTO do ambiente."""
    base = base or os.getenv("LIGA_MOMENTO_DIR", "/momento")
    nome = nome or os.getenv("MOMENTO", "")
    cand = os.path.join(base, nome) if nome else base
    if os.path.isdir(os.path.join(cand, "universo")):
        return cand
    # fallback: procura um subdiretorio que tenha universo/
    if os.path.isdir(base):
        for d in sorted(os.listdir(base)):
            p = os.path.join(base, d)
            if os.path.isdir(os.path.join(p, "universo")):
                return p
    raise FileNotFoundError("momento nao encontrado em %s (nome=%r)" % (base, nome))


def _ler(uni: str, nome: str, colunas: list[str]) -> list[dict]:
    with open(os.path.join(uni, nome), newline="") as f:
        return [dict(zip(colunas, linha)) for linha in csv.reader(f)]


def carregar_universo(momento_dir: str | None = None,
                      semente: int = SEMENTE) -> Universo:
    """Remonta o Universo a partir dos CSV de universo/ do momento."""
    mom = momento_dir or dir_do_momento()
    uni = os.path.join(mom, "universo")

    u = Universo(semente=semente)

    for r in _ler(uni, "categorias.csv", ["id", "descricao", "atributos_esperados"]):
        u.categorias.append({
            "id": int(r["id"]),
            "descricao": r["descricao"],
            "atributos_esperados": json.loads(r["atributos_esperados"]),
        })

    for r in _ler(uni, "produtos.csv",
                  ["id", "id_categoria", "categoria", "descricao",
                   "valor_unit", "atributos", "estoque", "ativo"]):
        u.produtos.append({
            "id": int(r["id"]),
            "id_categoria": int(r["id_categoria"]),
            "categoria": r["categoria"],
            "descricao": r["descricao"],
            "valor_unit": float(r["valor_unit"]),
            "atributos": json.loads(r["atributos"]),
            "estoque": int(r["estoque"]),
            "ativo": _b(r["ativo"]),
        })

    for r in _ler(uni, "pessoas.csv",
                  ["id", "nome", "sexo", "dt_nasc", "cpf", "email", "telefone",
                   "uf", "cidade", "dispositivo_padrao", "device_id", "created_at"]):
        u.pessoas.append({
            "id": int(r["id"]),
            "nome": r["nome"],
            "sexo": r["sexo"],
            "dt_nasc": r["dt_nasc"],
            "cpf": r["cpf"],
            "email": r["email"],
            "telefone": r["telefone"],
            "uf": r["uf"],
            "cidade": r["cidade"],
            "dispositivo_padrao": r["dispositivo_padrao"],
            "device_id": r["device_id"],
            "created_at": _iso(r["created_at"]),
        })

    for r in _ler(uni, "dispositivos.csv",
                  ["device_id", "modelo", "so", "qtd_donos", "compartilhado"]):
        u.dispositivos.append({
            "device_id": r["device_id"],
            "modelo": r["modelo"],
            "so": r["so"],
            "qtd_donos": int(r["qtd_donos"]),
            "compartilhado": _b(r["compartilhado"]),
        })

    # itens por pedido (universo/itens_pedidos.csv ja esta ordenado por pedido)
    itens_por_pedido: dict[int, list] = {}
    for r in _ler(uni, "itens_pedidos.csv",
                  ["id_pedido", "id_produto", "descricao", "categoria",
                   "qtde", "valor_unit", "valor_total"]):
        itens_por_pedido.setdefault(int(r["id_pedido"]), []).append({
            "id_produto": int(r["id_produto"]),
            "descricao": r["descricao"],
            "categoria": r["categoria"],
            "qtde": int(r["qtde"]),
            "valor_unit": float(r["valor_unit"]),
            "valor_total": float(r["valor_total"]),
        })

    for r in _ler(uni, "pedidos.csv",
                  ["id", "id_pessoa", "dt_venda", "valor_total", "fraude",
                   "motivo_fraude", "geohash", "lat", "lon", "dispositivo",
                   "device_id", "uf", "telefone"]):
        pid = int(r["id"])
        u.pedidos.append({
            "id": pid,
            "id_pessoa": int(r["id_pessoa"]),
            "dt_venda": _iso(r["dt_venda"]),
            "valor_total": float(r["valor_total"]),
            "itens": itens_por_pedido.get(pid, []),
            "auditoria": {
                "geohash": r["geohash"],
                "lat": float(r["lat"]),
                "lon": float(r["lon"]),
                "dispositivo": r["dispositivo"],
                "device_id": r["device_id"],
                "uf": r["uf"],
                "telefone": r["telefone"],
            },
            "fraude": _b(r["fraude"]),
            "motivo_fraude": _n(r["motivo_fraude"]),
        })
    # gerar_universo ordena os pedidos por dt_venda antes das extensoes;
    # reproduzimos a MESMA ordem para que o ruido caia nos mesmos pedidos.
    u.pedidos.sort(key=lambda p: p["dt_venda"])

    return u
