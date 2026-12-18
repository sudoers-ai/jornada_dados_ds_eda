# ==========================================================================
# Liga Sudoers - Analise Exploratoria de Dados (EDA) - atalhos
#
#   make ajuda      lista tudo
#
# Todo make corresponde a comandos docker (veja docs/comandos.md).
#
# Dois atalhos acompanham a trilha inteira:
#   make status          onde eu parei?  (os servicos e o resumo de cada etapa)
#   make conferir e=N    fiz certo?      (uma etapa, item por item)
# ==========================================================================
.DEFAULT_GOAL := ajuda
SHELL := /bin/bash
DC    := docker compose
NO_JUPYTER := $(DC) exec -T jupyter
PSQL  := psql -v ON_ERROR_STOP=1 -U sudoers -d liga_sudoers_dw

# o container do Jupyter roda com o seu usuario (os notebooks salvos ficam seus)
export UID := $(shell id -u)
export GID := $(shell id -g)

$(shell [ -f .env ] || cp .env.example .env 2>/dev/null)
-include .env
export PORTA_POSTGRES PORTA_JUPYTER

# Familia de imagens (2027.1) e momento de dados. Fonte da verdade: liga.versao.
# A peca comum liga.mk cuida do .liga.lock e dos alvos de familia/momento:
# instalar, atualizar, restaurar-momento, conferir-momento, liga-momento-instalado.
# Ganchos (antes do include): o banco carregado e o postgres; o nome do momento
# fica em liga.momento (gravado pela carga) e a conferencia roda no jupyter.
LIGA_SERVICO_BANCO := postgres
LIGA_SERVICO_DADOS := liga-dados
LIGA_VOLUME_BANCO  := pgdata
LIGA_DB_USER       := sudoers
LIGA_DB_NAME       := liga_sudoers_dw
LIGA_CMD_MOMENTO   := $(DC) exec -T postgres psql -tAqX -U sudoers -d liga_sudoers_dw -c "SELECT momento FROM liga.momento LIMIT 1"
LIGA_CMD_CONFERIR  := $(DC) exec -T jupyter python scripts/conferir_momento.py
include liga.mk

.PHONY: guarda-apagar ajuda verificar subir carregar status derruba limpar logs consertar diagnostico \
        jupyter psql sql conferir progresso gabarito refazer testar-trilha \
        cenario dica cenarios testar-cenarios \
        instalar atualizar restaurar-momento conferir-momento liga-momento-instalado \
        testar-docs testar-sem-solucao testar-com-solucao

ajuda:  ## mostra esta ajuda
	@echo ""
	@echo "  Liga Sudoers - Analise Exploratoria de Dados (EDA)"
	@echo "  ---------------------------------------------------------------"
	@grep -hE '^[a-zA-Z0-9_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
	  | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[1m%-16s\033[0m %s\n", $$1, $$2}'
	@echo ""
	@echo "  Etapas do make conferir e=N: 0 ambiente, 1 pergunta ao indicador,"
	@echo "  2 perfil e ausentes, 3 distribuicoes e extremos, 4 relacoes, 5 segmentos,"
	@echo "  6 hipoteses, 7 vazamento, 8 a IA sugeriu, 9 notebook reproduzivel"
	@echo "  Chamados do dia a dia (depois da trilha): make cenarios"
	@echo ""

# ---------------------------------------------------------------- ambiente
verificar:   ## confere Docker, portas e memoria ANTES de subir
	@bash scripts/verificar.sh

subir:       ## sobe o banco e o JupyterLab, e carrega a base do momento na primeira vez
	$(DC) up -d
	@echo "aguardando os containers ficarem prontos..."
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) bash carga/carregar.sh
	@echo ""
	@echo "  Tudo no ar. Abra o JupyterLab: http://localhost:$${PORTA_JUPYTER:-9222}"
	@echo "  Primeira vez? Continue em trilha/01_da_pergunta_ao_indicador/README.md"
	@echo "  Voltando?     make status mostra onde voce parou"
	@echo ""

carregar:    ## carrega a base (args=--limpar apaga TUDO e carrega de novo)
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) bash carga/carregar.sh $(args)

status:      ## onde eu parei? os servicos e o que ja foi feito em cada etapa
	@bash scripts/status.sh

derruba:     ## para os containers (MANTEM os dados e o seu trabalho)
	$(DC) down

limpar:      ## para tudo e APAGA o banco (os notebooks continuam na pasta)
	@SIM=$(SIM) bash scripts/limpar.sh

logs:        ## segue os logs de um servico (make logs s=jupyter)
	$(DC) logs -f $(s)

consertar:   ## recria os containers (NAO apaga os dados)
	$(DC) up -d --force-recreate
	@bash scripts/esperar.sh

diagnostico: ## junta tudo que o instrutor precisa para te ajudar
	@bash scripts/diagnostico.sh

# --------------------------------------------------------------- trabalho
jupyter:     ## mostra o endereco do JupyterLab
	@echo "  http://localhost:$${PORTA_JUPYTER:-9222}"

psql:        ## abre o psql na base (saia com \q)
	@docker exec -it ds_eda_postgres $(PSQL)

sql:         ## roda um arquivo .sql na base (make sql f=caminho.sql)
	@test -n "$(f)" || (echo "uso: make sql f=caminho/do/arquivo.sql" && exit 1)
	@$(NO_JUPYTER) psql -v ON_ERROR_STOP=1 -f $(f)

# ---------------------------------------------------------------- provas
conferir:    ## fiz certo? uma etapa (e=2) ou um chamado (c=j1)
	@if [ -n "$(e)" ]; then \
	   bash scripts/conferir.sh "$(e)"; \
	 elif [ -n "$(c)" ]; then \
	   bash scripts/cenario.sh conferir "$(c)"; \
	 else \
	   echo "uso: make conferir e=N   (etapa, de 0 a 9)   ou   make conferir c=j1"; \
	 fi

progresso:   ## o seu placar: o que ja esta pronto na trilha
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) python -m liga.progresso

gabarito:    ## grava a RESPOSTA pronta de uma etapa (make gabarito e=2)
	@test -n "$(e)" || (echo "uso: make gabarito e=N   (etapa, de 1 a 9)" && exit 1)
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) python -m liga.gabarito $(e)

refazer:     ## apaga os seus achados de uma etapa para refazer (make refazer e=2)
	@test -n "$(e)" || (echo "uso: make refazer e=N" && exit 1)
	@$(NO_JUPYTER) python -m liga.achados limpar $(e)

# ---------------------------------------------------------------- chamados do dia a dia
cenario:     ## abre um chamado do dia a dia (make cenario c=j1); c=0 desfaz os abertos
	@test -n "$(c)" || (echo "uso: make cenario c=j1   (c=0 desfaz os abertos; a lista: make cenarios)" && exit 1)
	@bash scripts/cenario.sh abrir "$(c)"

dica:        ## a proxima dica de um chamado (make dica c=j1)
	@test -n "$(c)" || (echo "uso: make dica c=j1" && exit 1)
	@bash scripts/cenario.sh dica "$(c)"

cenarios:    ## os chamados do dia a dia: abertos, resolvidos e as dicas vistas
	@bash scripts/cenario.sh listar

testar-trilha: ## (manutencao) executa todos os notebooks, em ordem, e confere
	@$(NO_JUPYTER) python tests/testar_trilha.py $(args)

testar-cenarios: ## (manutencao) abre, reprova e desfaz cada chamado; s=PASTA testa tambem as solucoes
	@bash scripts/esperar.sh
	@rm -rf saida/solucoes; if [ -n "$(s)" ]; then mkdir -p saida && cp -r "$(s)" saida/solucoes; fi
	@$(NO_JUPYTER) python tests/testar_cenarios.py $(if $(s),--solucoes saida/solucoes); r=$$?; rm -rf saida/solucoes; exit $$r

# ------------------------------------------------- familia de imagens / provas (unificacao)
testar-docs: ## (manutencao) confere os docs e a familia de imagens
	@python3 tests/conferir_docs.py
	@if [ -f checar_familia.py ]; then python3 checar_familia.py; else echo "  (checar_familia.py pendente: copie de comum/ com copiar_familia.sh)"; fi
	@$(MAKE) --no-print-directory conferir-videos

# Guarda: a prova publica apaga e refaz o seu trabalho (o schema achados do banco e chamados/) para testar do zero.
# So roda no CI (CI=true) ou com SIM=1; sem isso explica e sai sem apagar nada.
guarda-apagar:
	@if [ "$${CI:-}" = "true" ] || [ "$(SIM)" = "1" ]; then exit 0; fi; \
	  echo "Esta prova apaga e refaz o schema achados do banco e chamados/."; \
	  echo "Nada foi apagado. Rode só numa cópia de teste, com SIM=1 (make testar-sem-solucao SIM=1)."; \
	  exit 1

testar-sem-solucao: guarda-apagar subir ## (prova publica) etapas e chamados reprovam sem solucao, e os docs batem
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) python tests/reprova_vazio.py
	@$(NO_JUPYTER) python tests/testar_cenarios.py
	@$(MAKE) testar-docs

testar-com-solucao: subir ## (prova privada) aplica SOLUCOES: etapas e solucoes aprovam, erradas reprovam
	@test -n "$(SOLUCOES)" || (echo "uso: make testar-com-solucao SOLUCOES=caminho/das/solucoes" && exit 1)
	@test -d "$(SOLUCOES)" || { echo "A pasta de soluções não existe: $(SOLUCOES)"; exit 1; }
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) python tests/testar_trilha.py
	@rm -rf saida/solucoes; mkdir -p saida && cp -r "$(SOLUCOES)" saida/solucoes
	@$(NO_JUPYTER) python tests/testar_cenarios.py --solucoes saida/solucoes; r=$$?; rm -rf saida/solucoes; exit $$r

# restaurar-momento no ds_eda: a carga nao e initdb (precisa do jupyter para o
# ETL e as extensoes), entao o alvo do liga.mk - que so recria o banco - e
# complementado aqui para recarregar a base inteira do momento.
restaurar-momento:   # (ds_eda) recarrega a base do momento pelo jupyter (ETL + extensoes); descricao em liga.mk
	@if [ "$(SIM)" != "1" ]; then 	  echo "  Isto APAGA o banco e recarrega o momento $(MOMENTO)."; 	  printf "  Para confirmar, digite SIM: "; read r; 	  [ "$$r" = "SIM" ] || { echo "  Cancelado."; exit 1; }; 	fi
	@$(DC) up -d
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) bash carga/carregar.sh --limpar
	@echo "  Momento $(MOMENTO) recarregado."
