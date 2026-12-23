# -*- coding: utf-8 -*-
"""
Onde o seu trabalho fica gravado: o schema achados.

Nos notebooks voce chama:

    from liga import registrar
    registrar(N, campo=valor, outro_campo=valor)

Cada etapa de leitura e decisao termina gravando a SUA resposta. A conferencia
(make conferir e=N) le o que voce gravou e compara com o que os dados dizem.
Nada passa so por subir o ambiente: sem resposta gravada, a etapa reprova.

    python -m liga.achados limpar 2   -> make refazer e=2 (apaga os achados da etapa 2)
    python -m liga.achados limpar     -> apaga TODOS os achados
"""
import sys

from liga.banco import C, F, N, R, V, conexao


def _garantir(cur):
    cur.execute("CREATE SCHEMA IF NOT EXISTS achados")
    cur.execute("CREATE TABLE IF NOT EXISTS achados.respostas ("
                "  etapa integer NOT NULL,"
                "  chave text NOT NULL,"
                "  valor text,"
                "  PRIMARY KEY (etapa, chave))")


def _texto(v):
    if v is None:
        return None
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (list, tuple, set)):
        return ", ".join(str(x) for x in sorted(v, key=str))
    return str(v)


def _vazio(v):
    return v is None or (isinstance(v, (str, list, tuple, set)) and len(v) == 0)


def registrar(etapa, **respostas):
    """Grava (ou atualiza) as suas respostas de uma etapa.

    Com um campo ainda sem preencher, nada e gravado: o que voce ja tinha fica."""
    etapa = int(etapa)
    # lista do NumPy ou do pandas (array, Index, Series) vira lista comum
    respostas = {k: v.tolist() if hasattr(v, "tolist") else v for k, v in respostas.items()}
    faltam = [k for k, v in respostas.items() if _vazio(v)]
    if faltam:
        print("⬜ Falta preencher na célula «Sua vez»: %s. Nada foi gravado." % ", ".join(faltam))
        return
    con = conexao()
    try:
        cur = con.cursor()
        _garantir(cur)
        for chave, valor in respostas.items():
            cur.execute(
                "INSERT INTO achados.respostas (etapa, chave, valor) VALUES (%s, %s, %s) "
                "ON CONFLICT (etapa, chave) DO UPDATE SET valor = EXCLUDED.valor",
                (etapa, chave, _texto(valor)))
    finally:
        con.close()
    gravadas = ", ".join("%s=%s" % (k, _texto(v)) for k, v in respostas.items())
    print("%s✅ Resposta gravada (etapa %d):%s %s" % (V, etapa, F, gravadas))
    print("   %sConfira com: make conferir e=%d%s" % (C, etapa, F))


def lidas(etapa):
    """As respostas gravadas de uma etapa, como {chave: valor_texto}."""
    con = conexao()
    try:
        cur = con.cursor()
        _garantir(cur)
        cur.execute("SELECT chave, valor FROM achados.respostas WHERE etapa = %s", (int(etapa),))
        return {c: v for c, v in cur.fetchall()}
    finally:
        con.close()


def limpar(etapa=None):
    con = conexao()
    try:
        cur = con.cursor()
        _garantir(cur)
        if etapa in (None, "", "todas"):
            cur.execute("DELETE FROM achados.respostas")
            print("%s✅ Todos os achados foram apagados.%s" % (V, F))
        else:
            cur.execute("DELETE FROM achados.respostas WHERE etapa = %s", (int(etapa),))
            print("%s✅ Achados da etapa %s apagados.%s Refaca a etapa e grave de novo." % (V, etapa, F))
    finally:
        con.close()


def main(args):
    if args[:1] == ["limpar"]:
        limpar(args[1] if len(args) > 1 else None)
        return 0
    print("uso: python -m liga.achados limpar [N]")
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
