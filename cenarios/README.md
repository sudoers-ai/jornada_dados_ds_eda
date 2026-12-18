# 🚨 Os chamados do dia a dia: como são feitos

> ⬅️ [README principal](../README.md)

Para quem mantém o repositório. O aluno usa só os comandos do README.

## Um chamado é uma pasta

| Arquivo | O que é |
|---|---|
| `chamado.md` | o pedido: `# Título`, `**De:** quem pediu`, o que é "resolvido" e o passo a passo |
| `dica1.md` a `dica3.md` | onde olhar, o que está errado, como resolver |
| `consulta.sql` | o problema. O `make cenario` copia para `chamados/<c>.sql` e roda |
| `desfazer.sql` | apaga o que o chamado criou (o `make cenario c=0` usa) |
| `conferir.sql` | devolve linhas `(ok, texto)`; as linhas `-- objeto: schema.nome` dizem o que tem que existir |

E um arquivo comum a todos, o [`guarda.sql`](./guarda.sql): a base `loja` não pode mudar
(a foto é fixa, então as contagens também são). O motor fica em `liga/cenarios.py`; o
estado do aluno, em `.cenarios.json` e na pasta `chamados/`, os dois fora do git.

Os chamados desta disciplina são de **qualidade e análise de dados**: o problema está numa
consulta sobre a base `loja`, e a correção é a mesma decisão que o aluno toma na trilha
(ausência, grão, valores impossíveis). A base nunca é alterada: quem conserta é a consulta.

## Os níveis

* **🟢 Júnior:** o pedido diz o que está errado e onde olhar. A conferência aponta o problema.
* **🟡 Pleno:** o pedido traz só o sintoma, e a causa fica escondida. A conferência não diz
  qual coluna: ela conta o que ainda não bate e dá um exemplo. As dicas fazem o resto.
* **🔴 Sênior:** o pedido diz o que precisa acontecer, e o como é decisão do aluno.

> **Estão prontos os nove chamados:** 🟢 Júnior (`j1`–`j3`), 🟡 Pleno (`p1`–`p3`) e
> 🔴 Sênior (`s1`–`s3`). Cada um é uma pasta com os mesmos arquivos (`chamado.md`, três
> dicas, `consulta.sql`, `desfazer.sql` e `conferir.sql`). O motor, o `make cenarios` e os
> testes aceitam os nove.

## As regras

* **Nenhum atalho resolve.** O defeito fica numa peça nova (o schema `chamados`), que nem o
  `make gabarito` nem o `make carregar` consertam.
* **Só vale com o chamado aberto:** sem o `make cenario`, o `make conferir c=` reprova.
* **A última linha diz o que falta**, em português: é ela que a Jornada mostra.
* **O repositório não sabe de tokens.** O relógio, o preço das dicas e os tokens de conhecimento são da Jornada.
* **Sem solução aqui:** o repositório é público. As soluções ficam num lugar privado.

## Testar

```bash
make testar-cenarios            # abre, reprova, pede as 3 dicas e desfaz cada chamado
make testar-cenarios s=PASTA    # e aplica PASTA/j1.sql (...) e confere que passa
```

Se a pasta também tiver soluções erradas, com o nome `<c>.errada*.sql`
(`j1.errada1.sql`, `j1.errada2.sql`…), o teste aplica cada uma antes da certa e confere
que a conferência **reprova**: é a prova de que meia solução não fecha o chamado.

O teste guarda e devolve o estado do aluno, e falha se algo fora do schema `chamados` mudar.
