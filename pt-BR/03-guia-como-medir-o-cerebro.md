# Guia 3: como medir o cérebro (PET, MRS, EEG) e o que cada número diz

30 de dez. de 2026 · @Vinicios

## 1. Por que medir o cérebro é sempre indireto

Nos Guias 1 e 2 apareceram números como “17% maior” e palavras como PET, MRS e EEG. Este guia explica de onde eles vêm. A ideia central é simples: ninguém consegue colocar um termômetro em cada sinapse de uma pessoa viva, então cada técnica mede um **sinal de fora** (uma tensão no couro cabeludo, radiação de um traçador, uma resposta a um ímã) e depois a gente **infere** o que acontece dentro. Entre o sinal e a inferença há suposições, e quase toda controvérsia que o caderno de pesquisa registra mora ali.

O [OpenStax Psicologia 3.4](https://openstax.org/books/psychology-2e/pages/3-4-the-brain-and-spinal-cord) resume o que cada técnica de imagem entrega e o que perde. Um quadro-resumo do que a página diz:

| Técnica | O que a página diz que ela mostra | Limites que a página cita |
| --- | --- | --- |
| EEG | A atividade elétrica geral do cérebro, em frequência (ondas por segundo) e amplitude (altura), com precisão de milissegundos | Não diz onde a atividade acontece |
| PET | Onde um traçador radioativo se acumula; mapa grosseiro de áreas ativas | Pouco detalhe, não marca eventos com precisão no tempo e expõe o cérebro à radiação |
| MRI | Estrutura, a partir do sinal de átomos de hidrogênio num campo magnético forte | A página não lista limites da MRI |
| fMRI | Mudanças de atividade ao longo do tempo, pelo fluxo de sangue e oxigênio | A página não dá números de resolução |

As duas técnicas que mais aparecem no seu projeto, **MRS** e **a medida de receptores por PET**, **não estão** nessa página: ela não cobre espectroscopia por ressonância e só diz que o PET combinado com tomografia melhora a imagem da atividade de receptores, sem explicar como. Os passos 3 e 4 explicam as duas com as fontes que tenho e dizem onde a base de manual acaba.

**Analogia (não é da fonte):** medir o cérebro é como descobrir o que acontece numa festa pelo barulho que vaza pela parede: você ouve o volume e o ritmo (EEG), nota onde o lixo se acumula na porta (PET) ou vê a silhueta pela janela (ressonância), mas ninguém conta a conversa de cada pessoa. A analogia falha porque aqui as técnicas podem ser combinadas.

**O que a página não diz:** não dá número de eletrodos, resolução espacial do EEG nem resolução temporal da fMRI.

**Teste a si mesmo:** por que um estudo que mede EEG e um que mede PET podem dar respostas diferentes sobre a mesma pessoa sem que nenhum esteja errado?

## 2. EEG: as ondas, o que elas são e o que elas não dizem

O EEG usa eletrodos na cabeça para registrar a atividade elétrica geral do cérebro, sem precisar saber de onde ela vem ([OpenStax Psicologia 3.4](https://openstax.org/books/psychology-2e/pages/3-4-the-brain-and-spinal-cord)). O que sai é um traçado com **frequência** (quantas ondas por segundo, em hertz, Hz) e **amplitude** (a altura da onda). A precisão no tempo é de milissegundos, e por isso o EEG é usado em pesquisa do sono.

As ondas recebem nomes pela frequência. O que as páginas que abri sustentam:

- **Beta:** a vigília é dominada por ondas beta, que têm a frequência mais alta (13 a 30 Hz) e a menor amplitude, e tendem a variar mais; é o que diz uma [sugestão de revisão enviada ao OpenStax, na página de errata](https://openstax.org/errata/11360) (trecho de busca; é uma sugestão, e não o texto publicado do livro).
- **Alfa e teta:** o sono leve (estágio 1) está associado a ondas alfa e teta, e as primeiras ondas alfa aparecem no começo do estágio (mesma fonte). Outro manual cita a onda alfa como típica de quem está acordado e relaxado, seguida da teta ao adormecer ([OpenStax Fundamentos de Enfermagem 28.1](https://openstax.org/books/fundamentals-nursing/pages/28-1-concepts-of-sleep-and-rest), trecho de busca).
- **Delta:** começa num ciclo do sono não REM, junto com fusos e complexos K (mesma página de Enfermagem).

Nas páginas de manual que abri, só a faixa de beta (13 a 30 Hz) tem número. Para o projeto, o simulador e o caderno usam estas faixas, que são **escolha nossa** (convenção da área, marcada como tal): delta 1 a 4 Hz, teta 4 a 8, alfa 8 a 13, beta 13 a 30, gama 30 a 45 (alguns artigos vão até 47,5; por exemplo, [Scientific Reports 2023](https://doi.org/10.1038/s41598-023-39700-7), que usa 1-4, 4-8, 8-13, 13-30, 30-47,5). Para o TCC, cite a fonte da faixa que você usar.

**Por que o EEG não diz onde nem qual neurotransmissor:** ele soma o que muitas células fazem ao mesmo tempo, e a página diz que não dá localização. A leitura de que uma onda reflete “mais excitação” ou “mais inibição” é uma inferência, que o passo 5 discute.

**Analogia (não é da fonte):** o EEG é o som de um estádio: dá para ouvir se a torcida está gritando ou em silêncio e em que ritmo, mas não dá para saber o que cada torcedor disse. A analogia falha porque o cérebro tem ondas de várias frequências ao mesmo tempo, o que não acontece com um estádio com um único canto.

**O que as páginas de manual não dizem:** número de eletrodos, faixas de alfa, teta e delta (cobertas acima por artigos e por convenção do projeto) e a origem física do sinal (que células o geram).

**Teste a si mesmo:** duas pessoas têm o mesmo padrão de ondas em repouso. O que você pode e não pode concluir sobre os neurotransmissores delas?

## 3. PET: o traçador, o receptor e o BPND

O PET usa um **traçador**: uma substância com um átomo radioativo que a pessoa bebe ou recebe na veia. O [OpenStax Química 2e, 21.3](https://openstax.org/books/chemistry-2e/pages/21-3-radioactive-decay) diz que o isótopo emissor de pósitrons é produzido num cíclotron e ligado a uma substância que a parte do corpo estudada usa, e que o modo como o tecido usa esse composto “marcado” mostra como o órgão funciona (trecho de busca). O manual de Anatomia cita o exemplo mais conhecido: uma pequena injeção de glicose radioativa, o açúcar que as células usam como energia ([OpenStax A&P 2e, 2.1](https://openstax.org/books/anatomy-and-physiology-2e/pages/2-1-elements-and-atoms-the-building-blocks-of-matter), trecho de busca). Nesse uso, o PET mapeia **onde o cérebro gasta energia**.

O PET do seu projeto é de outro tipo. Em vez de glicose, o traçador é uma molécula desenhada para se prender a **um receptor específico**. No estudo de Smart et al. 2019 (Guia 2, passo 5), o traçador [11C]ABP688 se liga ao mGlu5, e a medida resultante é o **BPND**. Pelo resumo do estudo, ele é calculado como fND × (Bavail / KD) usando uma região de referência (a substância cinzenta do cerebelo). Em palavras:

- **Bavail** é a quantidade de receptor disponível para o traçador (livre, e não ocupado por outra molécula).
- **KD** é uma medida de quão firme o traçador se prende (quanto menor, mais firme).
- **fND** é a fração do traçador que fica livre no tecido, sem se prender a nada específico.
- A **região de referência** é uma área sem esse receptor, que serve de “linha de base” para subtrair o fundo (o resumo usa o cerebelo; que isso presume um cerebelo sem mGlu5 é conhecimento meu, que o resumo não diz).

Segundo a mesma página de Psicologia citada no passo 1, o PET é limitado: mostra pouco detalhe, não pinta eventos com precisão no tempo e expõe o cérebro à radiação. O manual descreve o PET como uma técnica em geral substituída pela fMRI e ainda usada, combinada com a tomografia, em certos contextos, inclusive para imagens da atividade de receptores em pesquisa sobre esquizofrenia.

**O que o BPND não é:** não é a quantidade de neurotransmissor, nem quanto ele está sendo liberado, nem o que a pessoa sente. É um sinal de ligação de um traçador, que depende de receptor, afinidade e fração livre. Se outra molécula já ocupa o receptor, o traçador encontra menos espaço, e o BPND cai sem que o número de receptores tenha mudado (isso é o que o caderno chama de ocupação; a lógica segue da fórmula, mas a frase em si não está numa página de manual que li).

O atlas de Hansen 2022, no caderno de pesquisa, junta vários traçadores de PET de 1.238 pessoas saudáveis em 19 receptores e transportadores, em 100 regiões do córtex, com valores em z-score (relativos, e não absolutos). Isso significa que, no atlas, “mais” quer dizer “mais que as outras regiões”, e não “tantas moléculas por milímetro cúbico”.

**Analogia (não é da fonte):** o PET de receptor é como medir quantas vagas de um estacionamento estão ocupadas por um tipo de carro marcado: você não vê quem mora no prédio, só quantas vagas esse tipo de carro encontrou livres. A analogia falha porque o “carro” ainda precisa de sinal de GPS (a radiação) e porque cada traçador tem sua própria afinidade.

**O que as fontes não dizem aqui:** como se desenha um traçador, como se valida que ele mede só aquele receptor e as doses de radiação. Não tenho página de manual sobre PET de receptor, só o resumo de Smart 2019 e a descrição geral dos manuais.

**Teste a si mesmo:** dois grupos têm BPND diferente no mesmo receptor. Cite três explicações possíveis que não são “um grupo tem mais receptores”.

## 4. Ressonância e MRS: o que é “GABA+” e “Glx”

A ressonância magnética (MRI) usa um campo magnético forte que faz os átomos de hidrogênio das células se mexerem; quando o campo é desligado, eles emitem sinais ao voltar, e tecidos de densidades diferentes emitem sinais diferentes, que o computador transforma em imagem ([OpenStax Psicologia 3.4](https://openstax.org/books/psychology-2e/pages/3-4-the-brain-and-spinal-cord)). A fMRI usa o mesmo princípio para acompanhar mudanças de fluxo de sangue e de oxigênio ao longo do tempo.

A **espectroscopia por ressonância magnética (MRS)** usa o mesmo tipo de sinal, mas, em vez de uma imagem, devolve **quanto de certas moléculas há num bloco de cérebro** (o bloco se chama *voxel*, um “pixel em 3D”). Esta é minha descrição geral; **nenhum manual que li explica a MRS**, e o caderno de pesquisa a usa a partir de artigos. O que os artigos do caderno dizem sobre os dois rótulos mais comuns, que é o que importa para você ler os números:

- **“GABA+”** não é só GABA: o sinal inclui também macromoléculas que aparecem na mesma posição do espectro (por isso o “+”).
- **“Glx”** soma glutamato e glutamina. A glutamina é um parente do glutamato que não é o neurotransmissor em si.
- Esses sinais medem quanto há de cada substância **no bloco inteiro**, e não numa sinapse. Que o bloco inclui o que está dentro e fora das células é conhecimento meu, que preciso ancorar numa fonte.

Um exemplo concreto, de [Thomson et al. 2024](https://doi.org/10.1093/cercor/bhae046) (lido por trechos): numa região do córtex parietal posterior, de 86 pessoas (31 crianças, 22 adolescentes e 33 adultos), GABA+ e Glx caíram bastante na infância e depois ficaram estáveis, e o GABA+ se relacionou à memória de reconhecimento. Os autores apontam como limites o uso de correções de relaxamento derivadas de adultos e o fato de ser uma região só.

**Analogia (não é da fonte):** a MRS é como pesar o conteúdo de um caminhão de mudança: você sabe quanto de livros, cadeiras e caixas veio no total, mas não sabe o que está em uso. A analogia falha porque o “caminhão” inclui o que está dentro e fora das células, e algumas caixas têm o mesmo rótulo (como o “+” do GABA+).

**O que as fontes não dizem aqui:** como a MRS funciona fisicamente, qual é o tamanho típico do bloco, quanto tempo leva um exame. Se o TCC precisar, é preciso achar uma página de manual de física médica sobre MRS.

**Teste a si mesmo:** um estudo diz “mais Glx no grupo X”. Por que isso não quer dizer “mais glutamato sendo liberado” e qual cuidado você tomaria antes de comparar com outro estudo que mediu só GABA+?

## 5. E/I e a inclinação 1/f: indicadores contestados

O Guia 1 (passo 6) definiu E/I como o equilíbrio entre excitação (glutamato) e inibição (GABA) de uma região. Como ninguém mede isso diretamente numa pessoa viva, o campo usa dois substitutos. O que segue vem do caderno de pesquisa (artigos lidos por resumo ou por trechos, com os níveis de leitura marcados lá), e **não** de manual:

**Substituto 1: a razão GABA/glutamato por MRS.** Steel et al. 2020 (R = 0,52, n = 220, 19 locais) e Rideaux et al. 2022 (7 tesla, n = 193) mostram que a razão estática é disputada. Rideaux e colegas não acharam uma razão comum de GABA+/Glx no córtex pré-frontal, mas acharam uma razão comum de GABA+/glutamato nos córtices pré-frontal e occipital, e concluem que GABA+ e glutamato medem o E/I melhor que o Glx. Como no passo 4, o que se mede é a soma do bloco, e não a sinapse.

**Substituto 2: a inclinação 1/f do EEG.** O espectro de potência é um gráfico de quanta potência há em cada frequência do EEG (passo 2). Ele cai com a frequência, como uma rampa, e a **inclinação aperiódica** é a inclinação dessa rampa, com a parte das ondas (alfa, beta) retirada. Gao et al. 2017 propuseram essa inclinação como um indicador de E/I. Chakravarty et al. 2025 afirmam que ela não é um previsor confiável, e o estado de vigília confunde a medida (o exemplo do sono ou da sonolência é meu, para ilustrar o que “vigilância” quer dizer).

**O que isso quer dizer para o simulador:** o projeto não deve apresentar E/I como um valor medido por pessoa, e sim como um parâmetro do modelo, com incerteza. Essa é uma decisão de projeto minha, para você aceitar ou mudar.

Um termo do caderno que aparece junto: **ganho**. Num modelo, é o quanto a saída de um grupo de neurônios responde a uma entrada. Como o modelo de Jansen-Rit com neuromodulação (Coronel-Oliveros 2021) usa um ganho excitatório e um inibitório, é neles que o simulador pretende “girar o botão” para representar um receptor mais ou menos presente. Essa ligação entre receptor e ganho é uma hipótese de modelagem do caderno, e não um fato medido.

**Analogia (não é da fonte):** a inclinação 1/f é como a queda do volume de um rádio do grave para o agudo: dá para medir o quão rápido o volume cai, e alguns pesquisadores usam isso como pista do equilíbrio de excitação e inibição. A analogia falha porque o rádio não muda de volume quando o ouvinte cochila, e o EEG muda.

**O que as fontes não dizem aqui:** como a MRS e o EEG se comparam na mesma pessoa, e qual dos dois indicadores se sustenta melhor. Os números acima vieram do caderno, onde o nível de leitura de cada artigo está marcado; confira-os lá antes de citar.

**Teste a si mesmo:** uma notícia diz “o cérebro de autistas tem desequilíbrio E/I” e cita uma inclinação 1/f. Que três perguntas você faria antes de aceitá-la?

## Teste de compreensão e gabarito

- Gabarito dos passos 1 a 3
  - **Passo 1:** EEG e PET medem coisas diferentes (ondas elétricas e ligação de um traçador), com resoluções diferentes, e cada uma exige uma inferência diferente, então respostas distintas não são contradição.
  - **Passo 2:** com o mesmo padrão de ondas em repouso, não se pode concluir qual neurotransmissor ou receptor está por trás; só que a soma da atividade elétrica é parecida.
  - **Passo 3:** BPND diferente pode vir de mais receptores, de um traçador que se prende com outra firmeza (afinidade) ou de outra fração livre do traçador; também de receptores ocupados por outra molécula.
- Gabarito dos passos 4 e 5
  - **Passo 4:** Glx soma glutamato e glutamina, e mede o bloco inteiro, não a liberação; antes de comparar, cheque se os dois estudos mediram a mesma coisa (GABA+, e não GABA puro) e a mesma região.
  - **Passo 5:** perguntas possíveis: qual a amostra e a idade? A inclinação foi medida acordado e em repouso? O que sustenta a ponte entre inclinação e E/I, dado que uma revisão de 2025 diz que ela não é previsor confiável?

## Glossário, fontes e limites

| Termo | O que é | Passo |
| --- | --- | --- |
| Traçador | Substância com átomo radioativo que mostra onde algo se acumula | 3 |
| BPND | Sinal de ligação do traçador: depende de receptor disponível, afinidade e fração livre | 3 |
| Afinidade (KD) | Quão firme o traçador se prende ao receptor | 3 |
| Região de referência | Área usada como linha de base na medida do PET | 3 |
| z-score | Valor relativo: quantos desvios acima ou abaixo da média | 3 |
| MRS | Medida de quanto de certas moléculas há num bloco de cérebro | 4 |
| Voxel | O bloco medido, um “pixel em 3D” | 4 |
| GABA+ | Sinal de GABA que inclui macromoléculas | 4 |
| Glx | Soma de glutamato e glutamina | 4 |
| Frequência e amplitude | Ondas por segundo e altura da onda | 2 |
| Espectro de potência | Gráfico da potência do EEG em cada frequência | 5 |
| Inclinação aperiódica (1/f) | Inclinação da queda da potência com a frequência | 5 |
| E/I | Equilíbrio entre excitação e inibição | 5 |
| Ganho | Quanto a saída de um grupo responde a uma entrada, num modelo | 5 |

Manuais (lidos como resumo do texto devolvido pelo meu leitor de páginas; confira números exatos no livro):

- [OpenStax Psicologia 2e, 3.4](https://openstax.org/books/psychology-2e/pages/3-4-the-brain-and-spinal-cord) (aberta e lida)
- Trechos de busca, páginas não abertas: [Química 2e, 21.3](https://openstax.org/books/chemistry-2e/pages/21-3-radioactive-decay), [A&P 2e, 2.1](https://openstax.org/books/anatomy-and-physiology-2e/pages/2-1-elements-and-atoms-the-building-blocks-of-matter), [Fundamentos de Enfermagem 28.1](https://openstax.org/books/fundamentals-nursing/pages/28-1-concepts-of-sleep-and-rest) e uma [sugestão de revisão (errata)](https://openstax.org/errata/11360)

Artigos: [Smart et al. 2019](https://doi.org/10.1007/s00259-018-4252-4) (só resumo) e [Thomson et al. 2024](https://doi.org/10.1093/cercor/bhae046) (lido por trechos). Steel 2020, Rideaux 2022, Gao 2017, Chakravarty 2025, Hansen 2022 e Coronel-Oliveros 2021 entram a partir do caderno; as referências completas e o nível de leitura de cada um estão lá.

Limites:

- Nenhum manual que li explica MRS nem PET de receptor; o guia diz onde usa o caderno em vez de manual.
- As faixas em Hz de alfa, teta e delta do projeto são convenção nossa (ver passo 2, atualizado); cite a fonte da faixa que usar.
- As analogias são minhas; não as cite.
- Eu não sou um leitor leigo: marque onde travar.

## Atualização da Rodada 11 (2026-12-30): potência absoluta ou relativa?

Ao ler estudos de EEG, repare se a potência é **absoluta** (quanta energia há em cada banda) ou **relativa** (que fatia do total cada banda ocupa). Elas podem dizer coisas diferentes: no bipolar, por exemplo, a maioria dos estudos mede potência absoluta e vê aumento em várias bandas ao mesmo tempo ([Su 2024](https://doi.org/10.3389/fnins.2024.1424666)); isso não diz qual fatia sobe. Na infância, a potência total cai com a idade e o pico alfa fica mais rápido. E o modelo não tem o "fundo" 1/f do EEG real, então as fatias dele não são a mesma medida das de pessoas.

## Atualização das Rodadas 8 a 11: como o modelo é medido com essas mesmas ferramentas

O simulador (Guia 7) produz um sinal parecido com EEG e é checado com duas medidas deste guia: a **fatia relativa de cada banda** e o **pico** (a frequência com mais potência). Dois cuidados que vêm do que você leu acima:

- O EEG real tem um "fundo" 1/f (passo 5); o modelo **não** tem. As fatias do modelo, portanto, não são a mesma medida das de pessoas, e o projeto não usa a inclinação 1/f como prova de equilíbrio E/I.
- Na literatura de **sincronia entre regiões**, uma medida usada é o parâmetro de ordem de Kuramoto, que varia de 0 (fases sem relação ou que se cancelam) a 1 (fases iguais). [Williams 2023](https://doi.org/10.1016/j.neuroimage.2023.120318) (texto aberto, lido por trechos) reporta, em MEG de 75 pessoas, 148 regiões e alfa de 8 a 12 Hz, média 0,05 e desvio 0,03. É um número de **comparação**, e não uma meta: o número de regiões, o filtro e a reconstrução de fontes diferem dos nossos. Para N fases independentes, o acaso dá cerca de 0,886/√N (0,089 com 100 regiões); um valor abaixo disso significa que as fases tendem a se cancelar, e a medida de Kuramoto não distingue isso de fases sem relação.
