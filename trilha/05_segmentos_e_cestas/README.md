# 5️⃣ Segmentos e cestas

> ⬅️ [README principal](../../README.md) · Etapa 5 de 9

| | |
|---|---|
| **Notebook** | `notebooks/05_segmentos_e_cestas.ipynb` |
| **Você constrói** | os grupos de clientes e os produtos comprados juntos; o segmento que explica a alta |
| **Tempo** | 35 minutos |

## 🎯 Por que esta etapa existe

A média geral esconde quem puxou a alta. Quebrar a devolução **por segmento** revela o grupo cuja taxa disparou no período recente.

É esse segmento que explica a subida — e vira a principal pista para a modelagem.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Aula 06 - Modelagem não supervisionada](https://www.youtube.com/watch?v=kQ7GWtphJyY)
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

No navegador (no Windows, o do próprio Windows): **http://localhost:9222**. Na barra da esquerda, dê dois cliques em **`05_segmentos_e_cestas.ipynb`**.

### 3. Rode as células, em ordem

Clique na primeira célula de código e aperte **`Shift + Enter`**. Repita até o fim, **lendo o texto entre as células**. Onde aparecer **Sua vez**, é você quem faz a conta e decide: troque cada `None` (ou lista vazia) da célula pela sua resposta e rode a célula, que grava com `registrar(5, ...)`.

O que observar pelo caminho:

| Seção | O que observar |
|---|---|
| 5.1 | a alta quebrada por forma de pagamento, e depois as suas quebras |
| 5.2 | as categorias mais presentes nos pedidos (cestas) |

## ✅ Como saber que deu certo

Você terminou quando consegue responder, sem olhar:

* Qual segmento explica a alta?
* Em que dimensão a alta se concentra?
* Por que a média geral escondia isso?

A sua resposta fica gravada quando a célula «Sua vez», já preenchida, mostra **Resposta gravada**. Rodar o notebook sem preencher não grava nada. A conferência compara o que você gravou com o que os dados dizem.

<!-- teste: make testar-trilha args="--notebook 05" -->
## ✔️ Confira a etapa 5

Antes, **salve o notebook** no JupyterLab (`Ctrl + S`). No terminal:

<!-- rodar: shell -->
```bash
make conferir e=5
```

```text
Conferindo a etapa 5 - Segmentos e cestas (trilha/05_segmentos_e_cestas/README.md)

  ✅ ...

✅ Etapa 5 conferida. Roteiro seguinte: ../06_hipoteses/README.md
```

Cada ❌ diz o que falta e dá uma dica — nunca o número pronto.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=5` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| O navegador não abre `localhost:9222` | `make status`; se a bolinha do `jupyter` não estiver verde, `make subir` |
| `ModuleNotFoundError: No module named 'liga'` | O notebook foi aberto fora da pasta `notebooks`. Abra pelo painel da esquerda, dentro de `notebooks/` |
| `make conferir e=5` reprova e você não sabe por quê | Leia a dica de cada ❌. Rode as células do notebook até o fim e salve (`Ctrl + S`) |

Mais casos no [FAQ](../../docs/faq.md).

## ✅ Antes de seguir

* [ ] Abri o JupyterLab e o notebook 05
* [ ] Rodei todas as células sem erro
* [ ] Gravei a resposta (segmento_responsavel, recorte)
* [ ] `make conferir e=5` termina com **✅ Etapa 5 conferida**

---

# ➡️ Continue em [As hipóteses](../06_hipoteses/README.md)
