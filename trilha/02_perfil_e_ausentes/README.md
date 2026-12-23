# 2️⃣ Perfil e ausentes

> ⬅️ [README principal](../../README.md) · Etapa 2 de 9

| | |
|---|---|
| **Notebook** | `notebooks/02_perfil_e_ausentes.ipynb` |
| **Você constrói** | o perfil de cada coluna e o motivo do que falta |
| **Tempo** | 40 minutos |

## 🎯 Por que esta etapa existe

Antes de explicar qualquer coisa, você precisa saber **em que confiar**. O perfilamento olha tipo, cardinalidade e, sobretudo, **o que falta**.

Dado que falta quase nunca falta ao acaso: ele some num padrão. Descobrir o padrão é o que separa "preencher com a média" (errado) de tratar a ausência direito.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Qualidade de Dados  Negócio Define, Você Executa!](https://www.youtube.com/shorts/Hg0D4-jEIWA) — corte rápido
- [Aula 02 - Tipos de Dados](https://www.youtube.com/watch?v=vr0Ku2Bzgqg)
- [Aula 12 - Imputação](https://www.youtube.com/watch?v=xj4fYhWtxAk)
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

No navegador (no Windows, o do próprio Windows): **http://localhost:9222**. Na barra da esquerda, dê dois cliques em **`02_perfil_e_ausentes.ipynb`**.

### 3. Rode as células, em ordem

Clique na primeira célula de código e aperte **`Shift + Enter`**. Repita até o fim, **lendo o texto entre as células**. Onde aparecer **Sua vez**, é você quem faz a conta e decide: troque cada `None` (ou lista vazia) da célula pela sua resposta e rode a célula, que grava com `registrar(2, ...)`.

O que observar pelo caminho:

| Seção | O que observar |
|---|---|
| 2.1 | quais colunas têm vazios, e quais se explicam pela própria estrutura |
| 2.2 | como um vazio se quebra por grupo, e depois a sua quebra |

## ✅ Como saber que deu certo

Você terminou quando consegue responder, sem olhar:

* Qual coluna tem a ausência plantada?
* A ausência é aleatória ou tem padrão?
* Por que preencher essa coluna com a média enganaria a análise?

A sua resposta fica gravada quando a célula «Sua vez», já preenchida, mostra **Resposta gravada**. Rodar o notebook sem preencher não grava nada. A conferência compara o que você gravou com o que os dados dizem.

<!-- teste: make testar-trilha args="--notebook 02" -->
## ✔️ Confira a etapa 2

Antes, **salve o notebook** no JupyterLab (`Ctrl + S`). No terminal:

<!-- rodar: shell -->
```bash
make conferir e=2
```

```text
Conferindo a etapa 2 - Perfil e ausentes (trilha/02_perfil_e_ausentes/README.md)

  ✅ ...

✅ Etapa 2 conferida. Roteiro seguinte: ../03_distribuicoes_e_extremos/README.md
```

Cada ❌ diz o que falta e dá uma dica — nunca o número pronto.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=2` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| O navegador não abre `localhost:9222` | `make status`; se a bolinha do `jupyter` não estiver verde, `make subir` |
| `ModuleNotFoundError: No module named 'liga'` | O notebook foi aberto fora da pasta `notebooks`. Abra pelo painel da esquerda, dentro de `notebooks/` |
| `make conferir e=2` reprova e você não sabe por quê | Leia a dica de cada ❌. Rode as células do notebook até o fim e salve (`Ctrl + S`) |

Mais casos no [FAQ](../../docs/faq.md).

## ✅ Antes de seguir

* [ ] Abri o JupyterLab e o notebook 02
* [ ] Rodei todas as células sem erro
* [ ] Gravei a resposta (coluna_mais_ausente, pct_ausente, segmento)
* [ ] `make conferir e=2` termina com **✅ Etapa 2 conferida**

---

# ➡️ Continue em [Distribuições e extremos](../03_distribuicoes_e_extremos/README.md)
