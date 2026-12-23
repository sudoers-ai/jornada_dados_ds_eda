# 8️⃣ A IA sugeriu

> ⬅️ [README principal](../../README.md) · Etapa 8 de 9

| | |
|---|---|
| **Notebook** | `notebooks/08_a_ia_sugeriu.ipynb` |
| **Você constrói** | a conferência de achados gerados por IA |
| **Tempo** | 30 minutos |

## 🎯 Por que esta etapa existe

Uma ferramenta de IA leu a base e "achou" quatro padrões (em [`ia/sugestoes.md`](../../ia/sugestoes.md)). Nada é verdade só por vir de uma IA.

Seu trabalho é **rejeitar com número**: o valor que derruba a sugestão falsa, não um "parece que não".

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Como os Vieses Afetam Modelos Previsivos](https://www.youtube.com/shorts/KQkx6nQ5IAk) — corte rápido
- [Aula 12 - Viés e Responsabilidade do Data Science](https://www.youtube.com/watch?v=kmfpmDpcOuY)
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

No navegador (no Windows, o do próprio Windows): **http://localhost:9222**. Na barra da esquerda, dê dois cliques em **`08_a_ia_sugeriu.ipynb`**.

### 3. Rode as células, em ordem

Clique na primeira célula de código e aperte **`Shift + Enter`**. Repita até o fim, **lendo o texto entre as células**. Onde aparecer **Sua vez**, é você quem faz a conta e decide: troque cada `None` (ou lista vazia) da célula pela sua resposta e rode a célula, que grava com `registrar(8, ...)`.

O que observar pelo caminho:

| Seção | O que observar |
|---|---|
| C1 a C4 | as quatro sugestões, cada uma checada com número |

## ✅ Como saber que deu certo

Você terminou quando consegue responder, sem olhar:

* Quais sugestões os dados sustentam?
* Quais os dados rejeitam, e com qual número?
* O que derruba cada sugestão que você rejeitou?

A sua resposta fica gravada quando a célula «Sua vez», já preenchida, mostra **Resposta gravada**. Rodar o notebook sem preencher não grava nada. A conferência compara o que você gravou com o que os dados dizem.

<!-- teste: make testar-trilha args="--notebook 08" -->
## ✔️ Confira a etapa 8

Antes, **salve o notebook** no JupyterLab (`Ctrl + S`). No terminal:

<!-- rodar: shell -->
```bash
make conferir e=8
```

```text
Conferindo a etapa 8 - A IA sugeriu (trilha/08_a_ia_sugeriu/README.md)

  ✅ ...

✅ Etapa 8 conferida. Roteiro seguinte: ../09_notebook_reproduzivel/README.md
```

Cada ❌ diz o que falta e dá uma dica — nunca o número pronto.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=8` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| O navegador não abre `localhost:9222` | `make status`; se a bolinha do `jupyter` não estiver verde, `make subir` |
| `ModuleNotFoundError: No module named 'liga'` | O notebook foi aberto fora da pasta `notebooks`. Abra pelo painel da esquerda, dentro de `notebooks/` |
| `make conferir e=8` reprova e você não sabe por quê | Leia a dica de cada ❌. Rode as células do notebook até o fim e salve (`Ctrl + S`) |

Mais casos no [FAQ](../../docs/faq.md).

## ✅ Antes de seguir

* [ ] Abri o JupyterLab e o notebook 08
* [ ] Rodei todas as células sem erro
* [ ] Gravei a resposta (ia_rejeitadas)
* [ ] `make conferir e=8` termina com **✅ Etapa 8 conferida**

---

# ➡️ Continue em [O notebook reproduzível](../09_notebook_reproduzivel/README.md)
