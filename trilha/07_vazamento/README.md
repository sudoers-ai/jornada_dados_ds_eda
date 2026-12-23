# 7️⃣ Vazamento à vista

> ⬅️ [README principal](../../README.md) · Etapa 7 de 9

| | |
|---|---|
| **Notebook** | `notebooks/07_vazamento.ipynb` |
| **Você constrói** | as variáveis que não existiriam na hora da decisão |
| **Tempo** | 25 minutos |

## 🎯 Por que esta etapa existe

Se a modelagem quer prever, **na hora da compra**, se o pedido será devolvido, algumas colunas da base só existem **depois** — e usá-las dá um modelo perfeito no papel e inútil na prática.

Isso é **vazamento de informação**. Achar essas armadilhas agora economiza meses depois.

## ▶️ Passo a passo

### 1. Confira que o ambiente está no ar

No terminal (no Windows, o do **Ubuntu**), na pasta do repositório:

<!-- rodar: shell -->
```bash
make status
```

A primeira linha tem que dizer `2 de 2 prontos`, com as duas bolinhas verdes. Se não: `make subir`.

### 2. Abra o notebook

No navegador (no Windows, o do próprio Windows): **http://localhost:9222**. Na barra da esquerda, dê dois cliques em **`07_vazamento.ipynb`**.

### 3. Rode as células, em ordem

Clique na primeira célula de código e aperte **`Shift + Enter`**. Repita até o fim, **lendo o texto entre as células**. Onde aparecer **Sua vez**, é você quem faz a conta e decide: troque cada `None` (ou lista vazia) da célula pela sua resposta e rode a célula, que grava com `registrar(7, ...)`.

O que observar pelo caminho:

| Seção | O que observar |
|---|---|
| 7.1 | a lista de colunas da base |
| 7.2 | a pergunta a fazer a cada coluna: ela já existe na hora da compra? |

## ✅ Como saber que deu certo

Você terminou quando consegue responder, sem olhar:

* Quais colunas não existiriam na hora da compra?
* Por que o alvo (devolvido) não entra como variável de entrada?
* O que o vazamento faz com o modelo?

A sua resposta fica gravada quando a célula «Sua vez», já preenchida, mostra **Resposta gravada**. Rodar o notebook sem preencher não grava nada. A conferência compara o que você gravou com o que os dados dizem.

<!-- teste: make testar-trilha args="--notebook 07" -->
## ✔️ Confira a etapa 7

Antes, **salve o notebook** no JupyterLab (`Ctrl + S`). No terminal:

<!-- rodar: shell -->
```bash
make conferir e=7
```

```text
Conferindo a etapa 7 - Vazamento à vista (trilha/07_vazamento/README.md)

  ✅ ...

✅ Etapa 7 conferida. Roteiro seguinte: ../08_a_ia_sugeriu/README.md
```

Cada ❌ diz o que falta e dá uma dica — nunca o número pronto.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=7` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| O navegador não abre `localhost:9222` | `make status`; se a bolinha do `jupyter` não estiver verde, `make subir` |
| `ModuleNotFoundError: No module named 'liga'` | O notebook foi aberto fora da pasta `notebooks`. Abra pelo painel da esquerda, dentro de `notebooks/` |
| `make conferir e=7` reprova e você não sabe por quê | Leia a dica de cada ❌. Rode as células do notebook até o fim e salve (`Ctrl + S`) |

Mais casos no [FAQ](../../docs/faq.md).

## ✅ Antes de seguir

* [ ] Abri o JupyterLab e o notebook 07
* [ ] Rodei todas as células sem erro
* [ ] Gravei a resposta (vazamentos)
* [ ] `make conferir e=7` termina com **✅ Etapa 7 conferida**

---

# ➡️ Continue em [A IA sugeriu](../08_a_ia_sugeriu/README.md)
