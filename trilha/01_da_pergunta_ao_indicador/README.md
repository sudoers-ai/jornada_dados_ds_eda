# 1️⃣ Da pergunta ao indicador

> ⬅️ [README principal](../../README.md) · Etapa 1 de 9

| | |
|---|---|
| **Notebook** | `notebooks/01_da_pergunta_ao_indicador.ipynb` |
| **Você constrói** | o enquadramento do problema: um indicador medível e o critério de resposta |
| **Tempo** | 30 minutos |

## 🎯 Por que esta etapa existe

A pergunta de negócio ("por que as devoluções subiram?") não dá para medir. O primeiro trabalho de ciência de dados é transformá-la numa **pergunta analítica**: um **indicador** (a taxa de devolução) e um **critério** ("a taxa recente é maior que a anterior?").

Sem isso, toda análise vira opinião. Com isso, os dados decidem.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Análise de Dados  Explorando o Território Estratégico](https://www.youtube.com/shorts/c2ND7kEgPBE) — corte rápido
- [Aula 07 - Metodologia CRISP-DM](https://www.youtube.com/watch?v=lYmb30gK3DU)
- [Aula 03 - Diferenças entre BI e Data Science](https://www.youtube.com/watch?v=hjhMhx9cqEM)
- [Aula 06 - Analise de Dados](https://www.youtube.com/watch?v=xxafVAQxHro)
<!-- videos:fim -->

## ▶️ Passo a passo

### 1. Confira que o ambiente está no ar

No terminal (no Windows, o do **Ubuntu**), na pasta do repositório:

<!-- rodar: shell -->
```bash
make status
```

A primeira linha tem que dizer `2 de 2 prontos`, com as duas bolinhas verdes. Se não: `make subir`.

### 2. Abra o notebook

No navegador (no Windows, o do próprio Windows): **http://localhost:9222**. Na barra da esquerda, dê dois cliques em **`01_da_pergunta_ao_indicador.ipynb`**.

### 3. Rode as células, em ordem

Clique na primeira célula de código e aperte **`Shift + Enter`**. Repita até o fim, **lendo o texto entre as células**. Onde aparecer **Sua vez**, é você quem faz a conta e decide: troque cada `None` (ou lista vazia) da célula pela sua resposta e rode a célula, que grava com `registrar(1, ...)`.

O que observar pelo caminho:

| Seção | O que observar |
|---|---|
| 1.1 | a taxa de devolução geral |
| 1.2 | o recorte no tempo, mostrado com o valor mediano do pedido |
| Sua vez | a taxa de devolução no total, no período recente e no anterior |

## ✅ Como saber que deu certo

Você terminou quando consegue responder, sem olhar:

* O que é a pergunta analítica, e qual o indicador?
* Qual o critério que diz que a resposta é "sim"?
* A alta é real ou é ruído?

A sua resposta fica gravada quando a célula «Sua vez», já preenchida, mostra **Resposta gravada**. Rodar o notebook sem preencher não grava nada. A conferência compara o que você gravou com o que os dados dizem.

<!-- teste: make testar-trilha args="--notebook 01" -->
## ✔️ Confira a etapa 1

Antes, **salve o notebook** no JupyterLab (`Ctrl + S`). No terminal:

<!-- rodar: shell -->
```bash
make conferir e=1
```

```text
Conferindo a etapa 1 - Da pergunta ao indicador (trilha/01_da_pergunta_ao_indicador/README.md)

  ✅ ...

✅ Etapa 1 conferida. Roteiro seguinte: ../02_perfil_e_ausentes/README.md
```

Cada ❌ diz o que falta e dá uma dica — nunca o número pronto.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=1` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| O navegador não abre `localhost:9222` | `make status`; se a bolinha do `jupyter` não estiver verde, `make subir` |
| `ModuleNotFoundError: No module named 'liga'` | O notebook foi aberto fora da pasta `notebooks`. Abra pelo painel da esquerda, dentro de `notebooks/` |
| `make conferir e=1` reprova e você não sabe por quê | Leia a dica de cada ❌. Rode as células do notebook até o fim e salve (`Ctrl + S`) |

Mais casos no [FAQ](../../docs/faq.md).

## ✅ Antes de seguir

* [ ] Abri o JupyterLab e o notebook 01
* [ ] Rodei todas as células sem erro
* [ ] Gravei a resposta (taxa_devolucao_pct, taxa_recente_pct, taxa_anterior_pct, subiu)
* [ ] `make conferir e=1` termina com **✅ Etapa 1 conferida**

---

# ➡️ Continue em [Perfil e ausentes](../02_perfil_e_ausentes/README.md)
