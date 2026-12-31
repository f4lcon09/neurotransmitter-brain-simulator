# Três modelos do cérebro

Rodada visual pedida por Vinicios depois de não gostar da superfície sólida: só o cérebro, em três versões. O site usa a versão de vidro (`vidro.html`).

1. **Vidro:** transparente, com luz correndo por dentro, pelas 2 conexões mais fortes de cada região.
2. **Pontos de luz:** 260 mil pontos espalhados por área; a onda acende os pontos.
3. **Sulcos acesos:** superfície escura; a luz aparece só dentro das dobras.

**O que é dado:** o ritmo, a força e a fase de cada região (simulação) e quais regiões se ligam (mapa medido, Hansen 2022). **O que é desenho:** a forma, a curva das linhas, o sentido e a velocidade da luz.

**Ver:** gere o site (`python -m brain_executor site`), copie esta pasta para `output/modelos` e abra `/modelos/` num servidor apontado para `output`. Usa `data.json`, `brain.bin.gz` e `text.js` do site; `cerebro.js` é uma cópia do `brain.js` de antes do vidro.

## Escolha: vidro, mais rápido e interativo (`vidro.html`)

Vinicios gostou do vidro e do movimento dos fios, e pediu "algo mais rapido e interativo com o mouse e cliques".

- **Mais rápido:** o tempo passa 12 vezes mais devagar que o real, e não 30.
- **Mouse:** a região apontada acende com as 5 ligações mais fortes dela; arrastar gira, a roda aproxima.
- **Clique:** um impulso branco se espalha pelas ligações mais fortes, até 4 passos, perdendo força. Até 4 cliques ao mesmo tempo.
- **Laranja é simulação; branco não é.** O clique só percorre o mapa medido (Hansen 2022). O mapa não diz o sentido das ligações. Velocidade, perda de força e número de passos são escolhas de desenho.

### Contraste do vidro

Vinicios receou que, em alguns ângulos, a transparência fizesse "virar tudo uma coisa só", e sugeriu melhorar os contrastes em vez de tirar a translucidez. Comparado antes e depois em seis ângulos, no mesmo instante do sinal: sulcos escuros que cobrem o que está atrás, luz suave no alto das dobras, contornos mais fracos e fios do fundo mais apagados que os da frente.
