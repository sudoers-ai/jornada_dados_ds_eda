#!/usr/bin/env bash
# ==========================================================================
# Carrega o Data Warehouse e monta a base de analise da disciplina.
#
#   bash carga/carregar.sh            carrega (se ainda nao estiver carregado)
#   bash carga/carregar.sh --limpar   apaga TUDO (inclusive os seus achados)
#                                     e carrega de novo
#
# Voce nao precisa ler este arquivo: ele e chamado pelo make carregar.
# Roda dentro do container jupyter.
#
# Passos: transacional -> ETL -> star schema (o mesmo DW da disciplina de
# modelagem) -> loja (o extrato achatado que voce vai explorar).
# ==========================================================================
set -euo pipefail
cd "$(dirname "$0")/.."
V="\033[92m"; C="\033[90m"; F="\033[0m"

export PGHOST="${PGHOST:-postgres}" PGUSER=sudoers PGPASSWORD=password
export PGOPTIONS="--client-min-messages=warning"
OLTP="psql -v ON_ERROR_STOP=1 -q -d liga_sudoers"
DW="psql -v ON_ERROR_STOP=1 -q -d liga_sudoers_dw"

ja=$($DW -tAc "SELECT count(*) FROM information_schema.tables WHERE table_schema = 'loja' AND table_name = 'pedidos'")
if [ "${1:-}" != "--limpar" ] && [ "$ja" != "0" ] \
   && [ "$($DW -tAc 'SELECT count(*) > 0 FROM loja.pedidos')" = "t" ]; then
  echo -e "${V}✅ A base já está carregada.${F} Nada foi alterado."
  echo "   Para apagar tudo e carregar de novo: make carregar args=--limpar"
  exit 0
fi

echo "Carregando a base da Liga Sudoers (leva menos de 1 minuto)..."
$OLTP -c "DROP SCHEMA public CASCADE; CREATE SCHEMA public;"
$DW   -c "DROP SCHEMA IF EXISTS loja CASCADE; DROP SCHEMA IF EXISTS achados CASCADE;
          DROP SCHEMA IF EXISTS chamados CASCADE; DROP SCHEMA IF EXISTS stg CASCADE;
          DROP SCHEMA IF EXISTS oltp CASCADE; DROP SCHEMA public CASCADE; CREATE SCHEMA public;"

echo -e "  1/5 transacional: modelo e cadastro"
$OLTP -f carga/ddl/01_oltp_schema.sql
$OLTP -f carga/ddl/02_oltp_dados_base.sql > /dev/null
$OLTP -f carga/ddl/03_oltp_evolucao.sql

echo -e "  2/5 transacional: 180 dias de pedidos"
python carga/carregar_historico.py

echo -e "  3/5 dimensional: o star schema"
$DW -f carga/ddl/04_dw_schema.sql
$DW -f carga/ddl/05_dw_evolucao.sql

echo -e "  4/5 ETL: do transacional para o dimensional"
for f in carga/etl/*.sql; do
  echo -e "     ${C}$(basename "$f")${F}"
  $DW -f "$f" > /dev/null
done
$DW -c "DROP SCHEMA IF EXISTS oltp CASCADE;"

echo -e "  5/5 base de analise: o extrato loja.pedidos"
$DW -f carga/eda/50_loja.sql > /dev/null
$DW -c "CREATE SCHEMA IF NOT EXISTS achados;"

# registra o momento carregado (o liga.mk le isto em conferir-momento)
MOM_NOME="${MOMENTO:-}"
if [ -z "$MOM_NOME" ]; then
  j=$(ls /momento/*/MOMENTO.json 2>/dev/null | head -1 || true)
  [ -n "$j" ] && MOM_NOME=$(basename "$(dirname "$j")")
fi
$DW -c "CREATE SCHEMA IF NOT EXISTS liga;
        CREATE TABLE IF NOT EXISTS liga.momento (momento text PRIMARY KEY);
        INSERT INTO liga.momento (momento) VALUES ('${MOM_NOME}') ON CONFLICT DO NOTHING;"

echo
$DW -c "SELECT (SELECT count(*) FROM loja.pedidos)                               AS pedidos,
               (SELECT count(*) FROM loja.pedidos WHERE idade IS NULL)           AS sem_idade,
               (SELECT count(*) FROM loja.pedidos WHERE devolvido)               AS devolvidos,
               (SELECT min(dt_venda) FROM loja.pedidos)                          AS de,
               (SELECT max(dt_venda) FROM loja.pedidos)                          AS ate;"
echo -e "${V}✅ Base carregada.${F}"
