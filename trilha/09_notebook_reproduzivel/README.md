# 9️⃣ O notebook reproduzível

> ⬅️ [README principal](../../README.md) · Etapa 9 de 9

| | |
|---|---|
| **Notebook** | `notebooks/09_notebook_reproduzivel.ipynb` |
| **Você constrói** | a análise entregue, com decisões e limites |
| **Tempo** | 20 minutos |

## 🎯 Por que esta etapa existe

Uma análise exploratória só vale se **roda do zero e dá o mesmo resultado**. Esta etapa fecha a entrega.

A conclusão (o driver da alta) e um número que tem de bater com a etapa 1: a análise fechando consigo mesma.

## ▶️ Passo a passo

### 1. Confira que o ambiente está no ar

No terminal (no Windows, o do **Ubuntu**), na pasta do repositório:

<!-- rodar: shell -->
```bash
make status
```

A primeira linha tem que dizer `2 de 2 prontos`, com as duas bolinhas verdes. Se não: `make subir`.

### 2. Abra o notebook

No navegador (no Windows, o do próprio Windows): **http://localhost:9222**. Na barra da esquerda, dê dois cliques em **`09_notebook_reproduzivel.ipynb`**.

### 3. Rode as células, em ordem

Clique na primeira célula de código e aperte **`Shift + Enter`**. Repita até o fim, **lendo o texto entre as células**. Onde aparecer **Sua vez**, é você quem faz a conta e decide: troque cada `None` (ou lista vazia) da célula pela sua resposta e rode a célula, que grava com `registrar(9, ...)`.

O que observar pelo caminho:

| Seção | O que observar |
|---|---|
| 9.1 | o resumo da conclusão |
| 9.2 | o driver e a taxa geral, que você recalcula do zero |
| 9.3 | o placar completo |

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [A importância do versionamento de dados](https://www.youtube.com/shorts/kWVAAT_fgEs) — corte rápido
<!-- videos:fim -->

## ✅ Como saber que deu certo

Você terminou quando consegue responder, sem olhar:

* Qual é a conclusão: o que puxa a devolução?
* A taxa geral fecha com a etapa 1?
* Quais são os limites da análise (dados que faltam, erros removidos)?

A sua resposta fica gravada quando a célula «Sua vez», já preenchida, mostra **Resposta gravada**. Rodar o notebook sem preencher não grava nada. A conferência compara o que você gravou com o que os dados dizem.

<!-- teste: make testar-trilha args="--notebook 09" -->
## ✔️ Confira a etapa 9

Antes, **salve o notebook** no JupyterLab (`Ctrl + S`). No terminal:

<!-- rodar: shell -->
```bash
make conferir e=9
```

```text
Conferindo a etapa 9 - O notebook reproduzível (trilha/09_notebook_reproduzivel/README.md)

  ✅ ...

✅ Etapa 9 conferida. Roteiro seguinte: ../../desafios/desafios.md
```

Cada ❌ diz o que falta e dá uma dica — nunca o número pronto.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=9` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| O navegador não abre `localhost:9222` | `make status`; se a bolinha do `jupyter` não estiver verde, `make subir` |
| `ModuleNotFoundError: No module named 'liga'` | O notebook foi aberto fora da pasta `notebooks`. Abra pelo painel da esquerda, dentro de `notebooks/` |
| `make conferir e=9` reprova e você não sabe por quê | Leia a dica de cada ❌. Rode as células do notebook até o fim e salve (`Ctrl + S`) |

Mais casos no [FAQ](../../docs/faq.md).

## ✅ Antes de seguir

* [ ] Abri o JupyterLab e o notebook 09
* [ ] Rodei todas as células sem erro
* [ ] Gravei a resposta (conclusao_driver, taxa_devolucao_pct)
* [ ] `make conferir e=9` termina com **✅ Etapa 9 conferida**

---

# ➡️ Continue em [Os desafios](../../desafios/desafios.md)
