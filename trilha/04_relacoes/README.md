# 4️⃣ Relações entre variáveis

> ⬅️ [README principal](../../README.md) · Etapa 4 de 9

| | |
|---|---|
| **Notebook** | `notebooks/04_relacoes.ipynb` |
| **Você constrói** | as variáveis que andam juntas, inclusive em curva |
| **Tempo** | 35 minutos |

## 🎯 Por que esta etapa existe

A correlação de Pearson só vê a relação **linear**. Duas variáveis podem ter correlação quase zero e, ainda assim, estarem muito relacionadas — em **curva**.

Por isso, além do coeficiente, você vai olhar a taxa de devolução por faixa de valor.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Correlação: quanto mais próximo de 1, mais forte](https://www.youtube.com/shorts/--VqBkeOmCg) — corte rápido
- [Aula 06 - Correlação: Relação entre variáveis](https://www.youtube.com/watch?v=gAdAnDHBcaA)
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

No navegador (no Windows, o do próprio Windows): **http://localhost:9222**. Na barra da esquerda, dê dois cliques em **`04_relacoes.ipynb`**.

### 3. Rode as células, em ordem

Clique na primeira célula de código e aperte **`Shift + Enter`**. Repita até o fim, **lendo o texto entre as células**. Onde aparecer **Sua vez**, é você quem faz a conta e decide: troque cada `None` (ou lista vazia) da célula pela sua resposta e rode a célula, que grava com `registrar(4, ...)`.

O que observar pelo caminho:

| Seção | O que observar |
|---|---|
| 4.1 | o coeficiente de correlação, e depois a taxa que você calcula em cada faixa |

## ✅ Como saber que deu certo

Você terminou quando consegue responder, sem olhar:

* A correlação linear entre valor e devolução é forte ou fraca?
* Qual faixa de valor devolve menos?
* Por que a correlação não via a relação?

A sua resposta fica gravada quando a célula «Sua vez», já preenchida, mostra **Resposta gravada**. Rodar o notebook sem preencher não grava nada. A conferência compara o que você gravou com o que os dados dizem.

<!-- teste: make testar-trilha args="--notebook 04" -->
## ✔️ Confira a etapa 4

Antes, **salve o notebook** no JupyterLab (`Ctrl + S`). No terminal:

<!-- rodar: shell -->
```bash
make conferir e=4
```

```text
Conferindo a etapa 4 - Relações entre variáveis (trilha/04_relacoes/README.md)

  ✅ ...

✅ Etapa 4 conferida. Roteiro seguinte: ../05_segmentos_e_cestas/README.md
```

Cada ❌ diz o que falta e dá uma dica — nunca o número pronto.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=4` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| O navegador não abre `localhost:9222` | `make status`; se a bolinha do `jupyter` não estiver verde, `make subir` |
| `ModuleNotFoundError: No module named 'liga'` | O notebook foi aberto fora da pasta `notebooks`. Abra pelo painel da esquerda, dentro de `notebooks/` |
| `make conferir e=4` reprova e você não sabe por quê | Leia a dica de cada ❌. Rode as células do notebook até o fim e salve (`Ctrl + S`) |

Mais casos no [FAQ](../../docs/faq.md).

## ✅ Antes de seguir

* [ ] Abri o JupyterLab e o notebook 04
* [ ] Rodei todas as células sem erro
* [ ] Gravei a resposta (corr_fraca, bin_menor_devolucao)
* [ ] `make conferir e=4` termina com **✅ Etapa 4 conferida**

---

# ➡️ Continue em [Segmentos e cestas](../05_segmentos_e_cestas/README.md)
