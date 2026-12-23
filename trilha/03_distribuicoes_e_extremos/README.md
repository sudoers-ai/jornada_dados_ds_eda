# 3️⃣ Distribuições e extremos

> ⬅️ [README principal](../../README.md) · Etapa 3 de 9

| | |
|---|---|
| **Notebook** | `notebooks/03_distribuicoes_e_extremos.ipynb` |
| **Você constrói** | a separação entre erro e raridade |
| **Tempo** | 40 minutos |

## 🎯 Por que esta etapa existe

Um histograma mostra valores extremos, mas não diz se são **erro** (impossível, tem de sair) ou **caso raro legítimo** (extremo, mas real, tem de ficar).

Quem decide é a regra de negócio, não o gráfico: valor negativo é erro; um móvel de R$ 8.000 é raridade.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [House Prices: entendendo a distribuição dos dados](https://www.youtube.com/shorts/rF3FS_5lBWg) — corte rápido
- [Aula 05 - Medidas de dispersão](https://www.youtube.com/watch?v=OQwU-hSo3kw)
- [Aula 07 - O que são Outliers?](https://www.youtube.com/watch?v=FJBTYt93YR4)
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

No navegador (no Windows, o do próprio Windows): **http://localhost:9222**. Na barra da esquerda, dê dois cliques em **`03_distribuicoes_e_extremos.ipynb`**.

### 3. Rode as células, em ordem

Clique na primeira célula de código e aperte **`Shift + Enter`**. Repita até o fim, **lendo o texto entre as células**. Onde aparecer **Sua vez**, é você quem faz a conta e decide: troque cada `None` (ou lista vazia) da célula pela sua resposta e rode a célula, que grava com `registrar(3, ...)`.

O que observar pelo caminho:

| Seção | O que observar |
|---|---|
| 3.1 | o mínimo negativo e o máximo gigante no valor |
| 3.2 | a contagem de erros |
| 3.3 | a contagem de casos raros, mas legítimos |

## ✅ Como saber que deu certo

Você terminou quando consegue responder, sem olhar:

* Quantos valores impossíveis há (erros a remover)?
* Quantos casos raros legítimos há (a manter)?
* Por que tirar os dois juntos apagaria clientes reais?

A sua resposta fica gravada quando a célula «Sua vez», já preenchida, mostra **Resposta gravada**. Rodar o notebook sem preencher não grava nada. A conferência compara o que você gravou com o que os dados dizem.

<!-- teste: make testar-trilha args="--notebook 03" -->
## ✔️ Confira a etapa 3

Antes, **salve o notebook** no JupyterLab (`Ctrl + S`). No terminal:

<!-- rodar: shell -->
```bash
make conferir e=3
```

```text
Conferindo a etapa 3 - Distribuições e extremos (trilha/03_distribuicoes_e_extremos/README.md)

  ✅ ...

✅ Etapa 3 conferida. Roteiro seguinte: ../04_relacoes/README.md
```

Cada ❌ diz o que falta e dá uma dica — nunca o número pronto.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=3` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| O navegador não abre `localhost:9222` | `make status`; se a bolinha do `jupyter` não estiver verde, `make subir` |
| `ModuleNotFoundError: No module named 'liga'` | O notebook foi aberto fora da pasta `notebooks`. Abra pelo painel da esquerda, dentro de `notebooks/` |
| `make conferir e=3` reprova e você não sabe por quê | Leia a dica de cada ❌. Rode as células do notebook até o fim e salve (`Ctrl + S`) |

Mais casos no [FAQ](../../docs/faq.md).

## ✅ Antes de seguir

* [ ] Abri o JupyterLab e o notebook 03
* [ ] Rodei todas as células sem erro
* [ ] Gravei a resposta (qtd_erros, qtd_raros_legitimos)
* [ ] `make conferir e=3` termina com **✅ Etapa 3 conferida**

---

# ➡️ Continue em [Relações entre variáveis](../04_relacoes/README.md)
