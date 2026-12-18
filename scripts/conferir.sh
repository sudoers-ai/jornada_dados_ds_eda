#!/usr/bin/env bash
# ==========================================================================
# make conferir e=N - "fiz certo?"  (N de 0 a 9)
#
# Confere UMA etapa da trilha, item por item, olhando o ESTADO do ambiente
# (os dados no banco, as respostas que voce gravou, os notebooks na pasta),
# e nao o que voce digitou no terminal. Nao mexe no seu trabalho.
#
# A conferencia confere os NUMEROS (os calculos, os totais, as faixas). A
# apresentacao - a narrativa, a escolha do grafico - nao e julgada aqui: ela
# vai para o Cogno, que pede ao professor a validacao manual.
#
#   0 ambiente | 1 pergunta ao indicador | 2 perfil e ausentes
#   3 distribuicoes e extremos | 4 relacoes | 5 segmentos e cestas
#   6 hipoteses | 7 vazamento | 8 a IA sugeriu | 9 notebook reproduzivel
# ==========================================================================
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh

e="${1:-}"
case "$e" in
  [0-9]) ;;
  *)
    echo "uso: make conferir e=N   (N é a etapa, de 0 a 9)"
    echo "     0 ambiente | 1 pergunta ao indicador | 2 perfil e ausentes"
    echo "     3 distribuições e extremos | 4 relações | 5 segmentos e cestas"
    echo "     6 hipóteses | 7 vazamento | 8 a IA sugeriu | 9 notebook reproduzível"
    echo "     Para conferir um chamado:  make conferir c=j1"
    exit 1 ;;
esac

exigir_no_ar || exit 1

estados=""
for s in $SERVICOS; do estados="$estados${estados:+,}$s=$(saude "$s")"; done

no_jupyter python -m liga.trilha conferir "$e" "$estados"
