# Proposta da demo pública

**Situação: em construção, sem publicar.** Escrito pelo Claude Code em 30/12/2026. O Vinicios escolheu os visuais Noite (tema escuro) e Atlas (tema claro) entre quatro opções, e pediu um cérebro mais bonito e mais interativo. Os quatro modelos estão guardados no computador dele, em `C:\Claudinho\demo-mockups`.

## O que o Vinicios decidiu
- **Público:** todos, de forma livre. O TCC só é entregue em cerca de 4 anos, então a demo cresce em versões.
- **Onde:** site no GitHub Pages.
- **IA:** ao vivo.
- **Aparência:** com escolha de tema.

## O que é proposta minha
Tudo o que vem abaixo: percurso, telas, textos, limites e ordem de construção.

### Ideia central
Quem abre a demo muda um mecanismo do cérebro simulado, vê o que acontece e entende **até onde dá para acreditar no resultado**. A tarefa que precisa funcionar é essa: mudar, ver e entender o limite, em cerca de dois minutos.

Como o público é qualquer pessoa, há duas entradas: um percurso guiado para quem começa do zero e um laboratório livre para quem quer mexer logo. Quem quer fontes encontra tudo em "Método".

### Regras das telas
1. O repouso experimental é o ponto de partida. O "típico" não aparece na demo: ele oscila perto de 5 Hz e fica quase todo sincronizado.
2. Mecanismos vêm antes de condições. Condições não ficam na primeira tela nem são vendidas como retrato de alguém.
3. Todo resultado mostra, ao lado, de onde vem: medido, simulado ou suposição nossa.
4. Uma ação principal por tela. Termo técnico só depois da explicação simples.
5. O aviso "não é diagnóstico" aparece em todas as telas, em uma linha.
6. Português e inglês, celular e computador, uso por teclado. Nenhuma cor é o único sinal de um resultado.

## Mapa

```
Início ──> Percurso (5 passos) ──> Laboratório ──> Condições
   └─────────────────────────────────^      │
Em todas: Perguntar (IA) · Método e fontes · tema · idioma
```

## Telas e textos

### 1. Início
Ação principal: **Começar o percurso**. Secundária: Ir direto ao laboratório.

```
┌──────────────────────────────────────────┐
│ Simulador cerebral     Tema  Idioma  Menu│
│                                          │
│            [ cérebro 3D girando ]        │
│                                          │
│ Mude um mecanismo do cérebro             │
│ e veja o que acontece                    │
│ Uma simulação de 100 regiões do córtex,  │
│ com as fontes e os limites à mostra.     │
│                                          │
│ [ Começar o percurso ]  Ir ao laboratório│
│ Educacional. Não é diagnóstico.          │
└──────────────────────────────────────────┘
```

Estados: carregando ("Montando o cérebro..."); sem 3D ("Seu navegador não abriu o 3D. O percurso funciona com imagens."); com menos movimento, o cérebro fica parado.

### 2. Percurso
Cinco passos, uma ideia por passo, com "Voltar", "Continuar" e "Pular para o laboratório".

| Passo | Título | Texto | O que se vê |
|---|---|---|---|
| 1 | Neurônios conversam por química | Um neurônio libera uma molécula, o neurotransmissor. Ela se liga a um receptor do neurônio seguinte. | Desenho da sinapse |
| 2 | Alguns sinais empurram, outros freiam | No modelo de livro-texto, o glutamato aproxima o neurônio do disparo e o GABA o afasta. Em outros casos, quem decide é o receptor. | Dois controles: empurrar e frear |
| 3 | Muitos neurônios juntos criam ritmos | O simulador não calcula cada neurônio. Ele calcula grupos, em 100 regiões ligadas por um mapa real de conexões. | Cérebro 3D com as regiões mudando de cor |
| 4 | Agora mude um mecanismo | Reduza o freio. No nosso modelo, o ritmo principal cai de 9,0 para 8,5 ciclos por segundo. | Botão "Menos GABA", com antes e depois |
| 5 | O que isso prova? | Mostra como este modelo reage. Não mostra como o seu cérebro funciona nem o que alguém sente. O tamanho da mudança (20%) é suposição nossa. | Três etiquetas: medido, simulado, suposição |

Fim: "Você já sabe o básico. Quer mexer sozinho?" com a ação **Abrir o laboratório**.

### 3. Laboratório
Ação principal: escolher um mecanismo. A comparação com o repouso aparece sozinha.

```
┌──────────────────────────────────────────┐
│ O que você quer mudar?                   │
│ GABA        [menos] [repouso] [mais]     │
│ Glutamato   [menos] [repouso] [mais]     │
│ Noradrenalina [menos] [repouso] [mais]   │
│                                          │
│ [ cérebro 3D ]     Ritmo    9,0 → 8,5 Hz │
│  Tocar  Girar      Força    8,4 → 9,4 mV │
│                    Bandas   [barras]     │
│                                          │
│ O que mudou: o ritmo ficou mais lento e  │
│ a oscilação, maior.                      │
│ [Simulado] [Tamanho: suposição nossa]    │
│ Por quê?  Ver os números  Perguntar à IA │
└──────────────────────────────────────────┘
```

- Um mecanismo por vez, porque só simulamos assim. Os resultados já vêm calculados: **a tela deve dizer isso** ("Resultados calculados antes; a página não simula na hora").
- "Mais opções" abre acetilcolina, nicotina e sono, cada um com o seu aviso. A nicotina precisa de um aviso próprio: no modelo o ritmo cai (9,0 para 8,7 Hz), e estudos de EEG lidos só no resumo relatam o contrário (`docs/handoff/019-answer.md`). O sono não mostra ondas lentas.
- Se nada muda, a tela diz: "Quase nada mudou. Neste modelo, a noradrenalina tem pouco efeito a partir do repouso."
- Estados: carregando, sem 3D (gráfico e números continuam) e erro ("Não consegui carregar os resultados. Tentar de novo.").

### 4. Condições
Ação principal: **Comparar hipóteses**.

Texto de abertura, sempre visível: "Estes cenários testam hipóteses da pesquisa, não retratam pessoas. Condições diferentes podem dar a mesma simulação, porque usam o mesmo mecanismo."

```
┌──────────────────────────────────────────┐
│ Síndrome de Down: três hipóteses         │
│ Menos inibição      Concorda em parte    │
│ Mais inibição       Discorda             │
│ Menos noradrenalina Discorda             │
│ Comparado à direção dos estudos de EEG.  │
│ Concordar não valida a hipótese.         │
│ [ Comparar hipóteses ]   Ver as fontes   │
└──────────────────────────────────────────┘
```

- Sem cérebro colorido ao lado do nome da condição na lista: daria a ideia de "cérebro da pessoa com...".
- Sem ranking, sem "você tem", sem teste ou questionário.
- Quando não há direção pesquisada, a tela diz isso.

### 5. Perguntar (IA ao vivo)
Ação principal: **Perguntar**.

Aviso antes do campo: "Sua pergunta é enviada à Groq, uma empresa de IA. Não escreva dados pessoais nem detalhes de saúde. A IA pode errar: confira os trechos citados."

| Estado | Texto |
|---|---|
| Vazio | Três perguntas sugeridas e o campo |
| Esperando | "Procurando nos guias e escrevendo..." |
| Resposta | Resposta, trechos usados e avisos do programa |
| Limite da pessoa | "Você chegou ao limite de perguntas de hoje. Veja as respostas prontas abaixo." |
| Limite do site | "A IA já respondeu tudo o que podia hoje. As respostas prontas continuam aqui." |
| Muita gente ao mesmo tempo | "Muitas pessoas perguntando agora. Tente de novo em um minuto." |
| Fora do ar | "A IA não respondeu. O resto da demo funciona normalmente." |
| Frase de crise | Contatos de ajuda (188, CVV). A pergunta não sai do navegador. |

Não há anotações salvas na versão pública.

### 6. Método e fontes
Ação principal: **Ver as fontes**. Seções: como o modelo funciona, o que é suposição nossa, onde ele erra, dados e licenças, quem fez e com que ajuda de IA.

Texto de "Onde ele erra": "No repouso simulado, 95% da potência fica na banda alfa e quase nada nas outras. Em pessoas, as bandas variam de uma região para outra, e o sinal tem um fundo que o modelo não tem. Achamos esse ponto por tentativa, sabendo o alvo. Ainda não temos números de pessoas para comparar."

## Temas
Três escolhas no topo: **Igual ao aparelho** (padrão), **Claro** e **Escuro**. O claro usa tom de papel, sem branco puro, para leitura e projetor. O escuro dá destaque ao cérebro. A escolha fica guardada só no navegador. As cores exatas serão propostas com amostras das telas, depois desta aprovação.

## IA ao vivo no GitHub Pages: o que é preciso
O GitHub Pages publica arquivos prontos ([documentação](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages)). Uma chave colocada ali ficaria visível para todos. Por isso a IA precisa de uma **peça separada**, pequena, que guarda a chave e aplica os limites.

```
Navegador ──> peça intermediária (guarda a chave, conta o uso) ──> Groq
```

- **Sugestão:** Cloudflare Workers. O plano gratuito informa 100.000 pedidos por dia, 10 ms de processamento por pedido e espaço para segredos ([limites](https://developers.cloudflare.com/workers/platform/limits/)). A página não diz se pede cartão. Falta testar se a busca nos guias cabe em 10 ms.
- **O gargalo é a Groq:** no teste feito com a conta do Vinicios, o limite foi de 100 perguntas por dia e cerca de 2 por minuto. A Groq conta por organização, não por visitante ([limites](https://console.groq.com/docs/rate-limits)), então **esse total vale para o site inteiro**.
- **Proposta de limite:** 5 perguntas por pessoa por dia, com respostas prontas e revisadas como reserva. O número é escolha minha.
- **Segurança:** a peça monta a pergunta e escolhe os trechos; o navegador manda só o texto da pergunta. Assim ninguém usa a conta como IA de uso geral. O filtro de crise roda no navegador e de novo na peça. Perguntas não são gravadas.
- **O Vinicios faz:** criar a conta e colocar a chave. Eu preparo o passo a passo.

## Dados e licenças
**Decidido em 31/12/2026:** o Vinicios aprovou usar o mapa de Hansen 2022 de forma aberta. As cinco conexões de cada região e os resultados da simulação são publicados com crédito, aviso de modificação e licença CC BY-NC-SA 4.0 (`brain_executor/DATA-LICENSE.txt`). A licença do código e dos textos próprios ainda é decisão dele. O texto abaixo é o de antes.
- Conexões e receptores vêm de Hansen 2022, com licença [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.pt-br): dar crédito, não usar para fins comerciais e, em material adaptado, manter a mesma licença.
- Proposta: publicar só resultados da simulação, com crédito, sem o mapa A4B2. **Mudou em 30/12/2026:** o cérebro mostra as cinco conexões mais fortes de cada região, tiradas do mapa de Hansen 2022. Antes de publicar, é preciso confirmar que a página segue a licença. **A confirmar:** se os resultados contam como material adaptado. O repositório ainda não tem licença.

## Antes de construir
A checagem com EEG ainda não usa a resposta 019 do Claude Science, que traz direções para infância, sono e nicotina. Isso precisa entrar antes da tela de Condições.

## Ordem de construção
1. **Versão 1, sem IA:** Início, Percurso, Laboratório, Condições, Método, temas e dois idiomas, no GitHub Pages.
2. **Versão 2, IA ao vivo:** peça intermediária, limites e respostas prontas.
3. **Depois, até o TCC:** testes com pessoas, comparação com dados reais, sono com ondas lentas e regiões específicas.

A versão 1 não depende da IA, então já dá para mostrar a demo enquanto a conta e os limites são resolvidos.

## A confirmar com o Vinicios
1. O nome da demo. Uso "Simulador cerebral" por enquanto.
2. As condições entram na versão 1, ou esperam mais pesquisa?
3. O seu nome aparece em "Quem fez"?
4. Posso trocar a ordem para IA só na versão 2?

## Não verificado
Nenhum texto foi testado com pessoas. Cores, contraste, leitor de tela e celular real só podem ser conferidos quando houver telas.
