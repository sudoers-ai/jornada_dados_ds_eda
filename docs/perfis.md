# 👩‍💻 Perfis

> ⬅️ [README principal](../README.md)

A análise exploratória é a parte do trabalho que mais perfis dividem. O que cada um faz
com a base `loja.pedidos`:

**Cientista de dados.** É o dono desta disciplina. Enquadra a pergunta, perfila os dados,
acha o padrão de ausência, separa erro de raridade, encontra as relações (inclusive as não
lineares) e sai com **hipóteses e variáveis candidatas** para a modelagem. Também é quem
rejeita o padrão falso sugerido por uma IA.

**Analista de negócio / BI.** Vive dos mesmos dados, mas pela pergunta de negócio. É de
quem vêm os chamados do dia a dia: "a idade média deu baixa", "a taxa por categoria não
fecha". O cuidado com ausência, grão e valores impossíveis é o que separa um número certo
de um número que vai para o slide errado.

**Engenheiro de dados.** Entregou o Data Warehouse e o extrato `loja`. O que o cientista
de dados descobre aqui (uma coluna que falta por canal, valores impossíveis) vira pedido de
melhoria na origem.

**Engenheiro de ML.** Recebe as hipóteses e as variáveis candidatas desta etapa — e a lista
de **vazamentos** a evitar. Uma EDA bem feita é o que impede um modelo de parecer ótimo no
notebook e falhar em produção.
