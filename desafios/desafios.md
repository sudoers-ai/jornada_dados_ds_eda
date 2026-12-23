# 🏁 Desafios

> ⬅️ [README principal](../README.md)

Terminou a trilha? Estes desafios não têm conferência automática: o entregável é a sua
**análise**, com número e decisão. Use a base `loja.pedidos` e `loja.itens`.

1. **O perfil completo da base.** Monte um relatório de perfilamento de todas as colunas:
   tipo, cardinalidade, % de ausência e, para as numéricas, mínimo, máximo e os quartis.
   Aponte, além da que você achou na etapa 2, qualquer outra coluna cuja ausência tenha padrão.

2. **A relação em U, medida.** Quantifique a relação não linear entre valor e devolução:
   quantas faixas de valor separam melhor a devolução? Mostre num gráfico e defenda o corte.

3. **A cesta de compras.** Com `loja.itens`, ache os pares de categorias que mais aparecem
   juntas no mesmo pedido. Há alguma cesta associada a mais devolução?

4. **A alta, destrinchada.** A alta das devoluções é só da categoria que você achou na
   etapa 5, ou há um segundo fator (UF, canal, forma de pagamento)? Prove com número.

5. **O risco de vazamento, na prática.** Escolha uma coluna de vazamento e mostre, com
   número, o quanto ela "prevê" a devolução — e por que esse número é uma ilusão.

Não há resposta única: o que vale é a análise reproduzível e a decisão justificada.
