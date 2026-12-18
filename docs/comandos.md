# ⌨️ Comandos

> ⬅️ [README principal](../README.md)

Todo comando da disciplina começa com `make`. Cada um é um atalho para `docker`.

## O dia a dia

| Comando | O que faz |
|---|---|
| `make ajuda` | lista todos os comandos |
| `make verificar` | confere Docker, portas e memória ANTES de subir |
| `make subir` | sobe o banco e o JupyterLab, e carrega a base na primeira vez |
| `make status` | onde eu parei? os serviços e o resumo de cada etapa |
| `make derruba` | para os containers, MANTENDO o seu trabalho (use ao fim da aula) |
| `make logs s=jupyter` | segue os logs de um serviço |

## A trilha

| Comando | O que faz |
|---|---|
| `make conferir e=2` | fiz certo? confere a etapa 2, item por item (de 0 a 9) |
| `make progresso` | o seu placar (o mesmo do `progresso()` no notebook) |
| `make gabarito e=2` | grava a resposta pronta da etapa 2 (para destravar) |
| `make refazer e=2` | apaga os seus achados da etapa 2 para refazer |

## Os chamados do dia a dia

| Comando | O que faz |
|---|---|
| `make cenarios` | lista os chamados: abertos, resolvidos e as dicas vistas |
| `make cenario c=j1` | abre o chamado `j1` |
| `make dica c=j1` | a próxima dica |
| `make conferir c=j1` | resolveu? |
| `make cenario c=0` | desfaz os chamados abertos |
| `make sql f=chamados/j1.sql` | recria a view do chamado a partir do seu arquivo |

## Quando algo dá errado

| Comando | O que faz |
|---|---|
| `make consertar` | recria os containers (NÃO apaga os dados) |
| `make carregar args=--limpar` | apaga a base e carrega de novo (zera os seus achados) |
| `make diagnostico` | junta tudo que o instrutor precisa para te ajudar |
| `make limpar` | apaga os containers e o banco deste projeto (pede confirmação) |
| `make psql` | abre o `psql` na base (saia com `\q`) |
