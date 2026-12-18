# -*- coding: utf-8 -*-
"""O seu placar na trilha:  make progresso  ou  progresso()"""
from liga.banco import C, F, N, V
from liga.conferir import examinar
from liga.contrato import ETAPAS


def progresso():
    feitas = 0
    print()
    print("%sO seu placar%s" % (N, F))
    print()
    for n in ETAPAS:
        _, pend = examinar(n)
        ok = not pend
        if ok:
            feitas += 1
            estado = "%s✅ respondida e conferida%s" % (V, F)
        else:
            estado = "%s⏳ a fazer%s" % (C, F)
        print("  Etapa %d  %-30s %s" % (n, ETAPAS[n]["titulo"], estado))
    total = len(ETAPAS)
    barra = "█" * feitas + "░" * (total - feitas)
    print()
    print("  %s  %d de %d etapas conferidas" % (barra, feitas, total))
    if feitas == total:
        print("  %s🏁 Trilha completa. Siga para os desafios: desafios/desafios.md%s" % (V, F))
    print()


if __name__ == "__main__":
    progresso()
