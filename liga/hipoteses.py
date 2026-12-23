# -*- coding: utf-8 -*-
"""
Conta as hipoteses da etapa 6: cada uma precisa de dado, recorte e indicador, e
nao vale repetir. Aceita as partes escritas como «Dado: ... Recorte: ...
Indicador: ...» ou separadas por ponto e virgula (tambem «·», «|» ou travessao).
"""
import re
import unicodedata

PARTES = ("dado", "recorte", "indicador")


def _sem_acento(texto):
    return "".join(c for c in unicodedata.normalize("NFKD", texto.lower()) if not unicodedata.combining(c))


def _tem_as_tres(frase):
    texto = _sem_acento(frase).replace("*", "").replace("`", "")
    achados = re.split(r"\b(%s)\b\s*[:=]" % "|".join(PARTES), texto)
    com_texto = {nome for nome, depois in zip(achados[1::2], achados[2::2]) if re.search(r"\w", depois)}
    if com_texto == set(PARTES):
        return True
    pedacos = re.split(r"[;|·]|\s[-–—]\s", texto)
    return len([p for p in pedacos if re.search(r"\w", p)]) >= 3


def contar_hipoteses(frases):
    """Quantas hipoteses diferentes e completas ha na lista. Diz o que recusou."""
    if isinstance(frases, str):
        frases = [frases]
    vistas = set()
    for numero, frase in enumerate(frases or [], 1):
        chave = " ".join(re.findall(r"\w+", _sem_acento(str(frase))))
        if not chave:
            continue
        if not _tem_as_tres(str(frase)):
            print("⬜ Hipótese %d não contou: escreva «Dado: ... Recorte: ... Indicador: ...» "
                  "(ou as três partes separadas por «;»)." % numero)
        elif chave in vistas:
            print("⬜ Hipótese %d não contou: é repetida." % numero)
        else:
            vistas.add(chave)
    return len(vistas)
