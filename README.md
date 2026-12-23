# 🔎 Liga Sudoers — Análise Exploratória de Dados

> 🗺️ **Na Jornada, este curso é «A causa que cada um inventa».** Você deixa os dados responderem: separa a pergunta do palpite, acha o padrão escondido e sabe quando o número engana.
> Veja onde ele fica no [Mapa da Jornada](https://sudoers-ai.github.io/#/mapa/jornada_dados_ds_eda) e [como a Jornada funciona](https://sudoers-ai.github.io/#/como).

> Parte da **Jornada de Dados**. A disciplina de modelagem
> ([`jornada_dados_modelagem_ds`](https://github.com/sudoers-ai/jornada_dados_modelagem_ds))
> transforma um Data Warehouse em tabelas para um modelo. **Aqui, antes de modelar
> qualquer coisa, você explora os dados** — e descobre em que dá para confiar.
>
> Este repositório é **autocontido**: não depende de nenhum outro. Você só precisa de
> Docker e `make`.

As devoluções da Liga Sudoers subiram, e cada diretor tem uma explicação. Um diz que é a
transportadora; outro, que é o app novo; outro, que é coisa de cliente mal cadastrado. O
seu trabalho, como cientista de dados, é deixar os **dados** responderem.

Você recebe um extrato pronto, `loja.pedidos`, e vai, etapa por etapa, enquadrar a
pergunta, perfilar os dados, separar erro de raridade, achar relações escondidas, isolar o
segmento que explica a alta, listar hipóteses, apontar as armadilhas de vazamento, rejeitar
os padrões falsos que uma IA sugeriu e, no fim, entregar uma análise que **roda do zero e
dá o mesmo resultado**.

---

## 🎯 O que você vai aprender

Não é "como treinar um modelo" (isso é a próxima disciplina). É **como olhar os dados antes
de modelar** — a parte que decide se o modelo vai funcionar na vida real.

| Conceito | A pergunta que ele responde |
|---|---|
| **Pergunta analítica** | "Qual indicador mede a minha pergunta de negócio?" |
| **Perfilamento e ausência** | "O que falta — e falta ao acaso ou com padrão?" |
| **Erro × raridade** | "Este valor extremo é defeito ou é um caso raro real?" |
| **Relação não linear** | "E se elas andam juntas, mas em curva?" |
| **Segmento** | "Quem, de fato, puxou o número para cima?" |
| **Vazamento de dados** | "Esta coluna existe na hora da decisão?" |
| **Reprodutibilidade** | "A minha análise dá o mesmo resultado amanhã?" |

---

## 🧭 Como a disciplina funciona

```
  VOCÊ EXPLORA                O REPOSITÓRIO CONFERE            VOCÊ DECIDE E GRAVA
┌─────────────────┐       ┌───────────────────────────┐     ┌──────────────────────┐
│ notebook guiado │       │ make conferir e=N         │     │ registrar(N, ...)    │
│ no JupyterLab   │ ────► │  ✅ a resposta bate        │ ──► │ a sua conclusão,     │
│ (pandas + plots)│       │  ❌ diz o que falta + dica │     │ gravada no banco     │
└─────────────────┘       └───────────────────────────┘     └──────────────────────┘
```

1. **Cada etapa é um notebook guiado.** Ele explica, mostra o dado e pede uma decisão. Como
   esta disciplina vem **antes** da de Python, os notebooks já vêm bem montados: você
   completa pouco código, lê, decide e **grava a resposta** (a célula `registrar(...)`). A
   célula «Sua vez» vem com `None`: rodar o notebook sem preencher não aprova a etapa.
2. **Toda etapa termina com uma prova.** `make conferir e=N` compara a sua resposta com o
   que os dados dizem. Se não bater, diz o que falta e dá uma dica — nunca o número pronto.
3. **Dois comandos dizem onde você está.** `make status` (onde parei?) e `make conferir e=N`
   (fiz certo?).
4. 🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=N` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

---

## ✅ Pré-requisitos

* [ ] **Docker** e **Docker Compose v2**
* [ ] **`make`**
* [ ] ~4 GB de RAM livres e ~4 GB de disco
* [ ] Um navegador (o JupyterLab abre nele)

> **Você não precisa instalar Python, Jupyter, pandas nem PostgreSQL.** Tudo roda em
> containers.

### 🪟 Estou no Windows (a maioria da turma)

Siga primeiro o guia **[Preparando o Windows](./docs/windows.md)** (WSL2, Docker Desktop e
`make`, ~20 minutos, uma vez só).

> ⚠️ No Windows, **os comandos da trilha são digitados no terminal do Ubuntu (WSL)**, nunca
> no PowerShell. O JupyterLab você abre no navegador do próprio Windows.

### 🐧 Estou no Linux ou no Mac

| Sistema | Como instalar o `make` |
|---|---|
| Ubuntu / Debian | `sudo apt update && sudo apt install make` |
| Fedora | `sudo dnf install make` |
| Mac | `xcode-select --install` |

---

## ▶️ Começando em 5 minutos

### 1. Baixe o repositório

Digite uma linha de cada vez:

```bash
mkdir -p ~/jornada
cd ~/jornada
git clone https://github.com/sudoers-ai/jornada_dados_ds_eda.git
cd jornada_dados_ds_eda
```

É a mesma pasta do botão **Instalar**, então a Jornada reconhece a cópia. Se ela já estiver aberta, recarregue a página.

Já baixou em outra pasta e ainda não clicou em **Instalar**? No terminal, crie a pasta com `mkdir -p ~/jornada`, mova o curso com `mv ~/jornada_dados_ds_eda ~/jornada/` (se você baixou em outro lugar, troque `~/jornada_dados_ds_eda` por ele) e recarregue a página. Se já clicou, peça ajuda na Recepção da Liga antes de mover.

### 2. Confira o terreno

```bash
make verificar
```

### 3. Instale as imagens

```bash
make instalar
```

Baixa as imagens da família **2027.1** (uma vez só; na primeira vez pode levar alguns
minutos). Elas são as mesmas em toda a Jornada.

### 4. Suba o ambiente

```bash
make subir
```

Na primeira vez ele **carrega a base a partir do momento da Liga** — o retrato
congelado do e-commerce (os mesmos 500 clientes, 200 produtos e 5.000 pedidos de
toda a Jornada), que chega pronto na imagem de dados (menos de um minuto). No fim,
abra o JupyterLab em **http://localhost:9222**.

### 5. Veja onde você está

```bash
make status
```

As linhas numeradas são as etapas da trilha; a linha com ➡️ diz por onde continuar.

### 6. Confira a etapa 0 (o ambiente)

```bash
make conferir e=0
```

---

## 🗺️ A trilha

Cada etapa tem um **roteiro** (README da pasta `trilha/`) e um **notebook** (pasta
`notebooks/`). Leia o roteiro, depois abra o notebook. Siga na ordem.

| # | Etapa | Notebook | Você constrói | A prova |
|---|---|---|---|---|
| 1 | [Da pergunta ao indicador](./trilha/01_da_pergunta_ao_indicador/README.md) | `01_da_pergunta_ao_indicador` | o enquadramento | a pergunta tem indicador e critério |
| 2 | [Perfil e ausentes](./trilha/02_perfil_e_ausentes/README.md) | `02_perfil_e_ausentes` | o perfil e o motivo do que falta | o padrão de ausência é achado |
| 3 | [Distribuições e extremos](./trilha/03_distribuicoes_e_extremos/README.md) | `03_distribuicoes_e_extremos` | erro × raridade | os erros saem, os raros ficam |
| 4 | [Relações entre variáveis](./trilha/04_relacoes/README.md) | `04_relacoes` | o que anda junto, em curva | a relação não linear é achada |
| 5 | [Segmentos e cestas](./trilha/05_segmentos_e_cestas/README.md) | `05_segmentos_e_cestas` | os grupos | o segmento que explica a alta |
| 6 | [As hipóteses](./trilha/06_hipoteses/README.md) | `06_hipoteses` | a lista do que testar | toda hipótese tem dado, recorte e indicador |
| 7 | [Vazamento à vista](./trilha/07_vazamento/README.md) | `07_vazamento` | as armadilhas | as colunas que vazam o futuro |
| 8 | [A IA sugeriu](./trilha/08_a_ia_sugeriu/README.md) | `08_a_ia_sugeriu` | a conferência dos achados da IA | os padrões falsos são rejeitados |
| 9 | [O notebook reproduzível](./trilha/09_notebook_reproduzivel/README.md) | `09_notebook_reproduzivel` | a análise entregue | roda do zero e dá o mesmo resultado |
| — | [Desafios](./desafios/desafios.md) | — | a sua análise | os seus entregáveis |

Tempo estimado: de 4 a 5 horas. O ambiente guarda o seu progresso entre uma aula e outra.

---

## 🚨 Chamados do dia a dia

Depois da trilha, vem o trabalho de verdade: alguém da empresa abre um chamado e o problema
aparece no seu ambiente. São nove: 🟢 Júnior (`j1` a `j3`), 🟡 Pleno (`p1` a `p3`) e
🔴 Sênior (`s1` a `s3`), do mais guiado ao mais aberto.

| Comando | O que faz |
|---|---|
| `make cenarios` | lista os chamados |
| `make cenario c=j1` | abre o chamado `j1` |
| `make dica c=j1` | a próxima dica (são 3) |
| `make conferir c=j1` | resolveu? |
| `make cenario c=0` | desfaz os chamados abertos |

Cada chamado é resolvido corrigindo uma **consulta** (o arquivo `chamados/j1.sql`), sem
mexer na base. Para quem mantém: [como os chamados são feitos](./cenarios/README.md).

---

## 🚪 O que subiu

| Serviço | Endereço | Para quê |
|---|---|---|
| **JupyterLab** | http://localhost:9222 | onde você explora |
| **PostgreSQL** | `localhost:9221`, banco `liga_sudoers_dw`, usuário `sudoers`, senha `password` | a base (se quiser usar outro cliente) |

O banco tem o Data Warehouse (schema `public`), a base de análise (`loja`), os seus
achados (`achados`) e, quando você abre um chamado, o schema `chamados`. O que você explora
é o [`loja.pedidos`](./dados/loja.md).

---

<!-- videos:inicio apoio -->
## 🎬 Cortes de apoio

Cortes rápidos para explorar, enxergar e questionar os dados.

**Explorar e enxergar os dados**

- [Análise de Dados  Explorando o Território Estratégico](https://www.youtube.com/shorts/c2ND7kEgPBE)
- [Exploração  Do Desconhecido à Interpretação](https://www.youtube.com/shorts/oSGeL1_u6aE)
- [Como identificar padrões nos dados (com exemplo)](https://www.youtube.com/shorts/lvsWUj6fK7Y)
- [House Prices: entendendo a distribuição dos dados](https://www.youtube.com/shorts/rF3FS_5lBWg)
- [Correlação: quanto mais próximo de 1, mais forte](https://www.youtube.com/shorts/--VqBkeOmCg)
- [Relatórios ou Dashboards  A Verdade Sobre Dados!](https://www.youtube.com/shorts/Ps6pYTzwkXc)

**Dados confiáveis e reproduzíveis**

- [Qualidade de Dados  Negócio Define, Você Executa!](https://www.youtube.com/shorts/Hg0D4-jEIWA)
- [A importância do versionamento de dados](https://www.youtube.com/shorts/kWVAAT_fgEs)

**Vieses nos modelos**

- [Como os Vieses Afetam Modelos Previsivos](https://www.youtube.com/shorts/KQkx6nQ5IAk)
<!-- videos:fim apoio -->

<!-- videos:inicio aprofundar -->
## Para aprofundar

Aulas do [Curso do Data Science até o Machine Learning](https://www.youtube.com/playlist?list=PLG3GQy8QFLFg) e do Curso de Python do canal que não ficaram em nenhuma etapa da trilha.

**EDA na prática**

- [Aula 09 - Fazendo EDA no Tintanic (Classificação)](https://www.youtube.com/watch?v=YSgRP76UBq8)
- [Aula 14 - Fazendo EDA Avançado no Tintanic (Classificação)](https://www.youtube.com/watch?v=gNVmpx-tSvg)
- [Aula 10 - Fazendo EDA Kaggle (parte 1) - Regressão (opcional)](https://www.youtube.com/watch?v=e3quRZ7mLQ8)
- [Aula 11 - Fazendo EDA Kaggle (parte 2) - Regressão (opcional)](https://www.youtube.com/watch?v=j9yq2QYYdpA)

**Pandas, para explorar**

- [Python (1.26) - Introdução, manipulação e visualização de dados no Pandas](https://www.youtube.com/watch?v=DMOymoucCLc)
- [Python (1.27) - Introdução, manipulação e visualização de Dados no Pandas - Parte 2](https://www.youtube.com/watch?v=K6NO40vcl_k)
- [Python (1.28) - Introdução, manipulação e visualização de Dados no Pandas - Parte 3](https://www.youtube.com/watch?v=2H38IZA3jd8)
- [Python (1.29) - Introdução, manipulação e visualização de Dados no Pandas - Parte 4](https://www.youtube.com/watch?v=9YFCfzlEEHc)

**A era da análise**

- [Capítulo 06 — A Era da Análise: Quando os Dados se Tornaram Território](https://medium.com/@aquino.vale/cap%C3%ADtulo-06-a-era-da-an%C3%A1lise-quando-os-dados-se-tornaram-territ%C3%B3rio-30b7c5f8585e) — artigo
<!-- videos:fim aprofundar -->

Deixe seu like e comentário nos vídeos: isso ajuda e incentiva o nosso trabalho.

---

## 📚 Material de apoio

* [📦 A base de análise (`loja`)](./dados/loja.md) — as colunas e de onde vêm
* [📐 O Data Warehouse de origem](./dados/dw.dbml) — o contrato do DW (abra no dbdiagram.io)
* [📖 Glossário](./docs/glossario.md) — ausência, outlier, vazamento… em português claro
* [🪟 Preparando o Windows](./docs/windows.md)
* [✅ Checklist do aluno](./docs/checklist.md)
* [❓ FAQ](./docs/faq.md)
* [⌨️ Comandos](./docs/comandos.md)
* [👩‍💻 Perfis](./docs/perfis.md)
* [🤖 As sugestões da IA](./ia/sugestoes.md) — usadas na etapa 8

---

## 🧰 Comandos do dia a dia

```bash
make ajuda          # lista todos os comandos
make status         # onde eu parei?
make conferir e=2   # fiz certo? confere a etapa 2 (de 0 a 9)
make progresso      # o seu placar
make cenarios       # os chamados do dia a dia
make derruba        # para tudo, MANTENDO o seu trabalho (use ao fim da aula)
make subir          # volta de onde parou
make diagnostico    # relatório completo para mandar ao instrutor
```

---

## 🤝 Contribuição

Contribuições são bem-vindas! Abra uma *issue* ou envie um *pull request*.

## 📜 Licença

Este projeto está licenciado sob a **Licença SUDOERS**.

---

# ➡️ Comece em [trilha/01_da_pergunta_ao_indicador/README.md](./trilha/01_da_pergunta_ao_indicador/README.md)
