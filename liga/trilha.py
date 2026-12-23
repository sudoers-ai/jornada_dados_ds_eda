# -*- coding: utf-8 -*-
"""
Onde eu parei? Fiz certo?

    python -m liga.trilha status          -> make status
    python -m liga.trilha conferir N      -> make conferir e=N  (N de 0 a 9)

Os dois olham o ESTADO do ambiente (a base no banco, as respostas que voce
gravou, os notebooks na pasta). Nenhum mexe no seu trabalho.
"""
import glob
import json
import os
import sys
import urllib.request

import psycopg2

from liga.banco import A, C, F, N, R, RAIZ, V, conexao
from liga.conferir import conferiu, examinar
from liga.contrato import ETAPAS, ULTIMA

SERVICOS = ("postgres", "jupyter")
DESAFIOS = "desafios/desafios.md"
PORTA_JUPYTER = os.getenv("PORTA_JUPYTER") or "9222"
JUPYTER = "http://localhost:%s" % PORTA_JUPYTER

CURTO = {0: "ambiente"}
CURTO.update({e: ETAPAS[e]["curto"] for e in ETAPAS})
TITULO = {0: "Ambiente"}
TITULO.update({e: ETAPAS[e]["titulo"] for e in ETAPAS})

falhas = avisos = 0


def passou(texto):
    print("  %s✅%s %s" % (V, F, texto))


def falhou(texto, itens=1):
    global falhas
    falhas += itens
    print("  %s❌%s %s" % (R, F, texto))


def lembrete(texto):
    global avisos
    avisos += 1
    print("  %s⚠️ %s %s" % (A, F, texto))


def nota(*linhas):
    for linha in linhas:
        print("  %s%s%s" % (C, linha, F))


def roteiro(n):
    if n == 0:
        return "README.md"
    return "trilha/%s/README.md" % ETAPAS[n]["folder"]


def notebook_path(n):
    if n == 0:
        return None
    achados = sorted(glob.glob(os.path.join(RAIZ, "notebooks", "%02d_*.ipynb" % n)))
    return achados[0] if achados else None


def notebook_nome(n):
    p = notebook_path(n)
    return os.path.basename(p) if p else "%02d_*.ipynb" % n


def celulas_rodadas(n):
    caminho = notebook_path(n)
    if not caminho:
        return 0, 0
    try:
        with open(caminho, encoding="utf-8") as fh:
            celulas = json.load(fh).get("cells", [])
    except (OSError, ValueError):
        return 0, 0
    codigo = [c for c in celulas if c.get("cell_type") == "code" and "".join(c.get("source", "")).strip()]
    return len([c for c in codigo if c.get("execution_count")]), len(codigo)


def ligar():
    try:
        return conexao().cursor()
    except psycopg2.OperationalError:
        return None


def um(cur, consulta, parametros=None):
    cur.execute(consulta, parametros)
    return cur.fetchone()[0]


def base_carregada(cur):
    try:
        return bool(um(cur, "SELECT to_regclass('loja.pedidos') IS NOT NULL")) and \
               um(cur, "SELECT count(*) FROM loja.pedidos") > 0
    except psycopg2.Error:
        return False


def resumo_base(cur):
    cur.execute("SELECT count(*), min(dt_venda), max(dt_venda) FROM loja.pedidos")
    n, de, ate = cur.fetchone()
    return "%s pedidos, de %s a %s" % ("{:,}".format(n).replace(",", "."), de, ate)


def jupyter_responde():
    try:
        with urllib.request.urlopen("http://localhost:8888/api", timeout=5) as r:
            return r.status == 200
    except Exception:                                   # noqa: BLE001
        return False


# --------------------------------------------------------- make conferir e=N
def etapa0(estados):
    if estados:
        if all(estados.get(s) == "healthy" for s in SERVICOS):
            passou("os 2 serviços estão prontos (healthy): %s" % ", ".join(SERVICOS))
        for s in SERVICOS:
            estado = estados.get(s, "ausente")
            if estado == "healthy":
                continue
            if estado == "starting":
                falhou("serviço %s ainda está iniciando: espere alguns segundos e confira de novo" % s)
            elif estado == "ausente":
                falhou("serviço %s não foi criado (passo 4 do README: make subir)" % s)
            else:
                falhou("serviço %s está parado (%s). Rode make subir; o motivo: make logs s=%s" % (s, estado, s))
    cur = ligar()
    if cur is None:
        if not estados or estados.get("postgres") == "healthy":
            falhou("o PostgreSQL não respondeu (make logs s=postgres; se precisar, make consertar)")
    elif base_carregada(cur):
        passou("base de análise carregada: loja.pedidos, %s" % resumo_base(cur))
    else:
        falhou("a base de análise não está carregada (make carregar)")
    if jupyter_responde():
        passou("JupyterLab responde: %s" % JUPYTER)
    elif not estados or estados.get("jupyter") == "healthy":
        falhou("o JupyterLab não respondeu (make logs s=jupyter; se precisar, make consertar)")
    achei = [n for n in ETAPAS if notebook_path(n)]
    if len(achei) == ULTIMA:
        passou("os %d notebooks da trilha estão na pasta notebooks/" % ULTIMA)
    else:
        faltam = ["notebooks/%s.ipynb" % ETAPAS[n]["notebook"] for n in ETAPAS if not notebook_path(n)]
        falhou("falta(m) %s (recupere só o que falta, sem mexer no resto: git checkout -- %s)"
               % (", ".join(faltam), " ".join(faltam)))


def etapa_normal(n):
    cur = ligar()
    if cur is None:
        falhou("o PostgreSQL não respondeu. Os containers estão no ar? (make status; make subir)")
        return
    if not base_carregada(cur):
        falhou("a base de análise não está carregada (make carregar)")
        return
    linhas, pend = examinar(n)
    global falhas
    falhas += len(pend)
    print("\n".join(linhas))
    rod, tot = celulas_rodadas(n)
    if tot and rod < tot and pend:
        print()
        lembrete("notebook %s rodado em parte (%d de %d células). Rode até o fim, grave a resposta "
                 "e salve com Ctrl + S" % (notebook_nome(n), rod, tot))
    if pend:
        print()
        nota("A resposta é gravada no notebook da etapa, com registrar(%d, ...)." % n,
             "🧭 Travou? Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo "
             "resolve. Leia o «Se deu errado» da etapa, rode make conferir e=%d para ver o que falta e peça "
             "ajuda na Recepção da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado "
             "ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde "
             "com uma dica enigmática, nunca com a resposta pronta." % n)


def cmd_conferir(n, estados):
    print()
    print("%sConferindo a etapa %d - %s%s (%s)" % (N, n, TITULO[n], F, roteiro(n)))
    print()
    if n == 0:
        etapa0(estados)
    else:
        etapa_normal(n)
    seguinte = roteiro(n + 1) if n < ULTIMA else DESAFIOS
    print()
    if falhas:
        print("%s%d %s a corrigir.%s O texto de cada ❌ diz como resolver. Roteiro desta etapa: %s"
              % (R, falhas, "item" if falhas == 1 else "itens", F, roteiro(n)))
        print()
        return 1
    if avisos:
        print("%s✅ Etapa %d conferida.%s %sVeja o lembrete acima (⚠️).%s Roteiro seguinte: %s"
              % (V, n, F, A, F, seguinte))
    else:
        print("%s✅ Etapa %d conferida.%s Roteiro seguinte: %s" % (V, n, F, seguinte))
    print()
    return 0


# --------------------------------------------------------------- make status
def marca(feito):
    return "%s✅%s" % (V, F) if feito else "%s⬜%s" % (C, F)


def cmd_status():
    cur = ligar()
    if cur is None:
        print("  %sO banco precisa responder para mostrar as etapas (make conferir e=0 diz o motivo).%s" % (A, F))
        print()
        return 0
    carregada = base_carregada(cur)
    estado0 = "   ".join([
        "%s %s" % (marca(carregada), "base carregada" if carregada else "base carregada (make carregar)"),
        "%s %s" % (marca(jupyter_responde()), "JupyterLab responde")])
    print("  %s%d %-18s%s  %s" % (N, 0, CURTO[0], F, estado0))
    if not carregada:
        print()
        print("  %s➡️  A base ainda não está carregada.%s Rode make carregar e, depois, make status." % (N, F))
        print()
        return 0
    feita = {}
    for n in ETAPAS:
        _, pend = examinar(n)
        feita[n] = not pend
        rod, tot = celulas_rodadas(n)
        if feita[n]:
            texto = "%s✅%s etapa %d respondida e conferida" % (V, F, n)
        elif rod:
            texto = "%s⚠️  etapa %d: notebook rodado, falta gravar/acertar a resposta%s" % (A, n, F)
        else:
            texto = "%s⬜%s etapa %d a fazer" % (C, F, n)
        print("  %s%d %-18s%s  %s" % (N, n, CURTO[n], F, texto))
    print()
    proxima = next((n for n in ETAPAS if not feita[n]), None)
    if proxima is None:
        print("  %s🏁 Trilha concluída.%s Agora são os desafios: %s" % (V, F, DESAFIOS))
    else:
        print("  %s➡️  Continue na etapa %d - %s%s" % (N, proxima, TITULO[proxima], F))
        print("     roteiro:  %s" % roteiro(proxima))
        print("     notebook: %s   (no JupyterLab: %s)" % (notebook_nome(proxima), JUPYTER))
    print("  %sO detalhe de uma etapa, item por item: make conferir e=%d   (de 0 a %d)%s"
          % (C, proxima if proxima is not None else ULTIMA, ULTIMA, F))
    print()
    return 0


def main():
    args = sys.argv[1:]
    if args[:1] == ["status"]:
        return cmd_status()
    if args[:1] == ["conferir"] and len(args) >= 2 and args[1].isdigit() and int(args[1]) <= ULTIMA:
        estados = dict(par.split("=", 1) for par in args[2].split(",")) if len(args) > 2 and args[2] else {}
        return cmd_conferir(int(args[1]), estados)
    print("uso: python -m liga.trilha status")
    print("     python -m liga.trilha conferir N   (N de 0 a %d)" % ULTIMA)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
