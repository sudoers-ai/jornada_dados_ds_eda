# 📖 Glossário

> ⬅️ [README principal](../README.md)

Os termos da análise exploratória, em português claro.

**EDA (análise exploratória de dados).** Olhar os dados antes de modelar: entender o que
tem, o que falta, o que é extremo e o que anda junto. Não decide nada sozinha — **levanta
hipóteses**.

**Pergunta de negócio × pergunta analítica.** "Por que as devoluções subiram?" é de
negócio. "A taxa de devolução dos últimos 45 dias é maior que a do período anterior?" é
analítica: tem um **indicador** (a taxa) e um **critério** de resposta.

**Indicador.** O número que você mede para responder à pergunta. Aqui, a taxa de devolução.

**Perfilamento.** Olhar, coluna por coluna, o tipo, a cardinalidade e o que falta.

**Ausência com padrão (MAR/MNAR).** Dado que falta raramente falta ao acaso. Quando a
ausência é **explicada por outra coluna** (a idade some no canal `app_novo`), preencher com
a média engana a análise: quem não tem idade não é um cliente "médio".

**Outlier × erro.** Um valor extremo pode ser **erro** (impossível: valor negativo — tem de
sair) ou **caso raro legítimo** (um móvel caro — tem de ficar). Quem decide é a regra de
negócio, não o histograma.

**Relação não linear.** Duas variáveis podem ter correlação de Pearson perto de zero e,
ainda assim, estarem muito relacionadas — em curva. A devolução × valor é um **U**: baixos
e altos devolvem mais; o meio, menos.

**Segmento.** Um recorte dos dados (uma categoria, uma UF, um canal). A média geral esconde
qual segmento puxou um número para cima.

**Hipótese (dado · recorte · indicador).** O que a modelagem vai testar depois. Só vale com
os três: onde olhar, qual corte e o que medir.

**Variável candidata.** Uma coluna que a exploração sugere como boa para prever o alvo.

**Vazamento de informação (*data leakage*).** Usar, para prever algo, uma coluna que só
existe **depois** do momento da decisão. Dá um modelo perfeito no notebook e inútil na
prática.

**Alvo.** A coluna que se quer prever (aqui, `devolvido`). Nunca entra como variável de
entrada.

**Reprodutibilidade.** A análise roda do zero e dá o mesmo resultado. Depende de dados
determinísticos (semente e data fixas) e de um notebook que roda de cima a baixo sem
pulos.

**Grão.** O que é uma linha da tabela. `loja.pedidos` é no grão do **pedido**;
`loja.itens`, no grão do **item**. Misturar os dois (num JOIN) conta o pedido várias vezes.
