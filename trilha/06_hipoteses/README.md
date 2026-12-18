# 6️⃣ As hipóteses

> ⬅️ [README principal](../../README.md) · Etapa 6 de 9

| | |
|---|---|
| **Notebook** | `notebooks/06_hipoteses.ipynb` |
| **Você constrói** | a lista do que testar, com variáveis candidatas |
| **Tempo** | 25 minutos |

## 🎯 Por que esta etapa existe

A exploração não conclui: ela **levanta hipóteses** para a modelagem testar depois.

Uma hipótese só vale com três coisas: **dado** (onde olhar), **recorte** (qual corte) e **indicador** (o que medir).

> 📺 **Aulas do canal** (opcionais, assista antes). Do [Curso do Data Science até o Machine Learning](https://www.youtube.com/playlist?list=PLG3GQy8QFLFg):
>
> - [Feature Engineering](https://www.youtube.com/watch?v=vG9AvjKCO5w&list=PLG3GQy8QFLFg) (17 min) — de onde saem as variáveis candidatas

## ▶️ Passo a passo

### 1. Confira que o ambiente está no ar

No terminal (no Windows, o do **Ubuntu**), na pasta do repositório:

<!-- rodar: shell -->
```bash
make status
```

A primeira linha tem que dizer `2 de 2 prontos`, com as duas bolinhas verdes. Se não: `make subir`.

### 2. Abra o notebook

No navegador (no Windows, o do próprio Windows): **http://localhost:9222**. Na barra da esquerda, dê dois cliques em **`06_hipoteses.ipynb`**.

### 3. Rode as células, em ordem

Clique na primeira célula de código e aperte **`Shift + Enter`**. Repita até o fim, **lendo o texto entre as células**. Onde aparecer **Sua vez**, é você quem decide e grava a resposta (a célula `registrar(6, ...)`).

O que observar pelo caminho:

| Seção | O que observar |
|---|---|
| 6.1 | o resumo do que você já descobriu |
| 6.2 | as três hipóteses, cada uma com dado, recorte e indicador |

## ✅ Como saber que deu certo

Você terminou quando consegue responder, sem olhar:

* Quais são as suas três hipóteses?
* Cada uma tem dado, recorte e indicador?
* Qual é a variável candidata mais forte?

A sua resposta fica gravada quando a célula `registrar(6, ...)` roda sem erro. A conferência compara o que você gravou com o que os dados dizem.

<!-- teste: make testar-trilha args="--notebook 06" -->
## ✔️ Confira a etapa 6

Antes, **salve o notebook** no JupyterLab (`Ctrl + S`). No terminal:

<!-- rodar: shell -->
```bash
make conferir e=6
```

```text
Conferindo a etapa 6 - As hipóteses (trilha/06_hipoteses/README.md)

  ✅ ...

✅ Etapa 6 conferida. Roteiro seguinte: ../07_vazamento/README.md
```

Cada ❌ diz o que falta e dá uma dica — nunca o número pronto. Travou mesmo? `make gabarito e=6` grava a resposta pronta (ela serve para destravar; o aprendizado é chegar nela sozinho).

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| O navegador não abre `localhost:9222` | `make status`; se a bolinha do `jupyter` não estiver verde, `make subir` |
| `ModuleNotFoundError: No module named 'liga'` | O notebook foi aberto fora da pasta `notebooks`. Abra pelo painel da esquerda, dentro de `notebooks/` |
| `make conferir e=6` reprova e você não sabe por quê | Leia a dica de cada ❌. Rode as células do notebook até o fim e salve (`Ctrl + S`) |

Mais casos no [FAQ](../../docs/faq.md).

## ✅ Antes de seguir

* [ ] Abri o JupyterLab e o notebook 06
* [ ] Rodei todas as células sem erro
* [ ] Gravei a resposta (variavel_candidata, n_hipoteses)
* [ ] `make conferir e=6` termina com **✅ Etapa 6 conferida**

---

# ➡️ Continue em [Vazamento à vista](../07_vazamento/README.md)
