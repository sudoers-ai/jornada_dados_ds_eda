# -*- coding: utf-8 -*-
"""
A prova de cada etapa: compara a SUA resposta gravada com o que os dados dizem.

    make conferir e=2        (no terminal)
    conferir(2)              (no notebook)

A conferencia NUNCA entrega o numero certo: ela diz que ainda nao bate e da
uma dica.
"""
import hashlib
import sys

from liga import achados, referencia
from liga.banco import A, C, F, N, R, V
from liga.contrato import ETAPAS


def _num(texto):
    return float(str(texto).strip().replace(",", "."))


def _bool(texto):
    return str(texto).strip().lower() in ("true", "1", "sim", "verdadeiro", "yes", "t")


def _conjunto(texto):
    return {p.strip().lower() for p in str(texto).split(",") if p.strip()}


def _resumo(tipo, texto):
    if tipo == "conjunto":
        limpo = ",".join(sorted(_conjunto(texto)))
    else:
        limpo = str(texto).strip().lower()
    return "sha256:" + hashlib.sha256(limpo.encode("utf-8")).hexdigest()


def _bate(spec, gravado, esperado):
    tipo = spec["tipo"]
    aceitos = esperado if isinstance(esperado, tuple) else (esperado,)
    if str(aceitos[0]).startswith("sha256:"):        # decisao: so o resumo fica no curso
        return _resumo(tipo, gravado) in aceitos
    try:
        if tipo == "num":
            return abs(_num(gravado) - float(esperado)) <= spec.get("tol", 0)
        if tipo == "bool":
            return _bool(gravado) == bool(esperado)
        if tipo == "texto":
            return str(gravado).strip().lower() == str(esperado).strip().lower()
        if tipo == "conjunto":
            esp = esperado if isinstance(esperado, (list, tuple, set)) else str(esperado).split(",")
            return _conjunto(gravado) == {str(x).strip().lower() for x in esp}
        if tipo == "min":
            return _num(gravado) >= spec["minimo"]
    except (ValueError, TypeError):
        return False
    return False


def examinar(etapa):
    """Confere UMA etapa e devolve (linhas do relatorio, pendencias)."""
    etapa = int(etapa)
    campos = ETAPAS[etapa]["campos"]
    linhas, pend = [], []

    def ok(texto):
        linhas.append("  %s✅%s %s" % (V, F, texto))

    def erro(texto, *detalhes):
        pend.append(texto)
        linhas.append("  %s❌%s %s" % (R, F, texto))
        for d in detalhes:
            linhas.append("       %s" % d)

    gravado = achados.lidas(etapa)
    try:
        esperado = referencia.referencia(etapa)
    except Exception:                                   # noqa: BLE001
        erro("não consegui ler a base loja (o ambiente está no ar? make status)")
        return linhas, pend

    for campo, spec in campos.items():
        rotulo = spec["rotulo"]
        valor = gravado.get(campo)
        if valor is None or str(valor).strip() == "":
            erro("falta gravar: %s" % rotulo,
                 "preencha a célula «Sua vez» de notebooks/%s.ipynb (registrar(%d, %s=...))"
                 % (ETAPAS[etapa]["notebook"], etapa, campo),
                 "e rode a célula")
            continue
        if _bate(spec, valor, esperado[campo]):
            ok("%s: %s" % (rotulo, valor))
        else:
            erro("%s: a sua resposta (%s) ainda não bate com os dados" % (rotulo, valor),
                 "dica: %s" % spec["dica"])
    return linhas, pend


def conferiu(etapa=None, silencioso=True):
    """Confere e devolve True se estiver tudo certo."""
    if etapa in (None, "", "todas"):
        return all(conferiu(e, silencioso) for e in ETAPAS)
    etapa = int(etapa)
    linhas, pend = examinar(etapa)
    if not silencioso:
        print()
        print("%sConferindo a etapa %d - %s%s" % (N, etapa, ETAPAS[etapa]["titulo"], F))
        print()
        print("\n".join(linhas))
        print()
        if pend:
            print("%s❌ %d pendência(s) na etapa %d.%s Grave a resposta certa e confira de novo."
                  % (R, len(pend), etapa, F))
            print("   %s🧭 Travou? Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo "
                  "resolve. Leia o «Se deu errado» da etapa, rode make conferir e=%d para ver o que falta e peça "
                  "ajuda na Recepção da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado "
                  "ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde "
                  "com uma dica enigmática, nunca com a resposta pronta.%s" % (C, etapa, F))
        else:
            print("%s✅ Etapa %d conferida!%s" % (V, etapa, F))
        print()
    return not pend


def conferir(etapa=None):
    """Confere uma etapa e mostra o relatorio (uso no notebook)."""
    conferiu(etapa, silencioso=False)


def main():
    etapa = sys.argv[1] if len(sys.argv) > 1 else "todas"
    return 0 if conferiu(etapa, silencioso=False) else 1


if __name__ == "__main__":
    raise SystemExit(main())
