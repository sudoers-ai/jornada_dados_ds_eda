# ❓ FAQ — erros comuns e como resolver

> ⬅️ [README principal](../README.md)

## O ambiente

**`make: command not found`.** No Windows, você está no PowerShell: abra o terminal do
**Ubuntu** (veja [Preparando o Windows](./windows.md)). No Linux/Mac, instale o `make`.

**`Cannot connect to the Docker daemon`.** O Docker não está aberto. No Windows, abra o
Docker Desktop e espere a baleia parar; no Linux, `sudo systemctl start docker`.

**`ports are not available` / `address already in use`.** Outro programa usa a porta 9221
ou a 9222. Abra o `.env` e troque `PORTA_JUPYTER` ou `PORTA_POSTGRES` por outra do mesmo
bloco (ex.: `PORTA_JUPYTER=9232`). Rode `make verificar` e `make subir` de novo.

**Um serviço não fica verde no `make status`.** Veja o motivo com `make logs s=postgres`
(ou `s=jupyter`). Se precisar, `make consertar` recria os containers sem apagar os dados.

## A base e o JupyterLab

**`http://localhost:9222` não abre.** Rode `make status`; espere `2 de 2 prontos`. Se o
`jupyter` não estiver verde, `make subir`.

**`relation "loja.pedidos" does not exist`.** A base não foi carregada. Rode `make carregar`.

**`ModuleNotFoundError: No module named 'liga'`.** O notebook foi aberto fora da pasta
`notebooks`. Feche e abra pelo painel da esquerda, dentro de `notebooks/`.

**O gráfico não aparece.** Rode de novo a célula que calcula os dados e, depois, a do
gráfico.

## A trilha

**`make conferir e=N` reprova e eu não sei por quê.** Leia a **dica** de cada ❌: ela diz o
que olhar, sem entregar o número. Rode as células do notebook até o fim e confira se a
célula «Sua vez» mostrou **Resposta gravada**. Se ela disse que falta preencher, troque o
`None` pela sua resposta e rode de novo.

**Gravei a resposta e mesmo assim reprova.** O valor que você gravou não bate com o que os
dados dizem. Refaça o cálculo da etapa. Para recomeçar a etapa do zero: `make refazer e=N`.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=N` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

**Mudei de máquina / recarreguei: os números vão mudar?** Não. A base é determinística
(foto fixa em 2026-09-01). `make carregar args=--limpar` sempre reconstrói a mesma base.

## Os chamados

**`make conferir c=j1` diz que o chamado não está aberto.** Abra com `make cenario c=j1`.

**Resolvi no banco e não fechou.** O chamado se resolve na **consulta** (no arquivo
`chamados/j1.sql`), não mexendo na base `loja`. A conferência percebe se a base mudou.

---

Não resolveu? Rode `make diagnostico`, copie a saída e mande ao instrutor.
