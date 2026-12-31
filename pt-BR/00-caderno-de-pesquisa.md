# Caderno de pesquisa: simulador de neurotransmissores

30 de dez. de 2026 · @Vinicios

## Objetivo e fases

O projeto é um simulador e analisador de neurotransmissores para o portfólio no GitHub, com duas camadas: um núcleo de pesquisa com profundidade e incerteza explícita, e uma camada didática simples para apresentar em escolas e universidades. A ideia didática central é mostrar como o cérebro reage ao seu próprio universo interno, o que prepara a conexão futura com leitores de ondas cerebrais.

| Fase | O que entrega | Estado |
| --- | --- | --- |
| 1. Pesquisa | Revisão da literatura, o código do executor cerebral e uma demo HTML | Em andamento (6 rodadas de pesquisa e 5 guias de aprofundamento feitos; lacunas abertas listadas mais abaixo) |
| 2. Simulação com dados externos | Executor rodando contra dados públicos | Não iniciada |
| 3. Leitor neural | Sinais do próprio Vinicios comparados às simulações | Não iniciada (a mais cara) |

Condições de interesse: autismo, síndrome de Down, bipolaridade, borderline e cérebro típico, com diferenças entre homens e mulheres ao longo das fases da vida.

## Como o cérebro é feito e como a atividade vira sensação

Este capítulo vai do tecido à experiência, em seis degraus. Os degraus de 1 a 4 têm consenso bem estabelecido em manuais abertos de neurociência, que estão linkados; o degrau 5 é onde a ciência ainda discorda, e eu marco isso. O simulador do projeto trabalha nos degraus 2 a 4 (populações de neurônios, receptores e o sinal elétrico resultante), e não no degrau 5 (o sentimento em si).

### Degrau 1: de que o cérebro é feito

O tecido é feito de dois grandes grupos de células. Os **neurônios** processam e transmitem sinal; o NIH fala em cerca de 100 bilhões no cérebro humano, com muito mais glias ([NIH Catalyst](https://irp.nih.gov/catalyst/22/3/the-other-brain)). As **glias** não participam diretamente da sinalização elétrica entre neurônios, mas sustentam essa sinalização e ajudam a definir os contatos sinápticos ([Purves, Neuroscience, 2ª ed.](https://www.ncbi.nlm.nih.gov/books/NBK10869/)). No sistema nervoso central há três tipos:

| Célula | O que faz | Fonte |
| --- | --- | --- |
| Astrócito | Ajuda a manter a barreira hematoencefálica e produz fatores tróficos (moléculas que sustentam as células) | [Intro. à Neurociência, MSU](https://openbooks.lib.msu.edu/introneuroscience1/chapter/cells-of-the-nervous-system-glia/) |
| Oligodendrócito | Envolve axônios em mielina, que acelera a condução do sinal; um único oligodendrócito pode mielinizar até 50 segmentos de axônio | [Intro. à Neurociência, MSU](https://openbooks.lib.msu.edu/introneuroscience1/chapter/cells-of-the-nervous-system-glia/) |
| Micróglia | Célula imune do cérebro; remove detritos e participa da poda de sinapses; estima-se que seja 10 a 15% das células do cérebro | [Univ. do Oregon](https://opentext.uoregon.edu/neurobiology/chapter/cells-of-the-nervous-system-glia/); [QBI, Univ. de Queensland](https://qbi.uq.edu.au/node/2175) |

A substância branca recebe o nome da mielina que envolve os axônios; é onde ficam as “estradas” de longa distância entre regiões ([QBI](https://qbi.uq.edu.au/node/2175)). A substância cinzenta concentra os corpos celulares e as sinapses, que é onde ocorre a maior parte do processamento. Esta última frase é conhecimento geral meu, ainda sem fonte citada.

### Degrau 2: a sinapse, onde a química vira sinal

Quase toda a comunicação entre neurônios é química. O que a página do [Purves, 2ª ed., cap. 6](https://www.ncbi.nlm.nih.gov/books/NBK10795/) que abri mostra é só isto: o número total de neurotransmissores não é conhecido, mas passa de 100, e eles se dividem em duas categorias, os de molécula pequena, que mediam ações rápidas, e os neuropeptídeos, que modulam funções mais lentas e contínuas. O ciclo da sinapse é conhecimento geral meu, ainda sem fonte citada: síntese e empacotamento em vesículas, liberação dependente de cálcio, ligação a receptores do neurônio seguinte e remoção rápida.

O neurotransmissor não tem efeito próprio: o efeito depende do receptor. Os itens abaixo são conhecimento geral meu, ainda sem trecho de livro-texto citado (as páginas do Purves que abri só mostraram os títulos de seção): o glutamato é o principal excitatório do cérebro, e o GABA (e a glicina) os principais inibitórios; dopamina, serotonina e noradrenalina, as aminas biogênicas, atuam mais como moduladores. Há duas famílias de receptor: aquelas em que o próprio receptor é um canal iônico (rápidas, como AMPA e NMDA para glutamato) e aquelas em que receptor e canal são moléculas separadas ligadas por uma cascata dentro da célula (lentas, moduladoras, como o mGlu5 do estudo de Smart).

O efeito em cada neurônio receptor é um potencial pós-sináptico, excitatório ou inibitório, e esses potenciais se somam. Isso é conhecimento geral meu, ainda sem fonte citada, e não abri nenhuma página do Purves sobre o tema: o excitatório aproxima o neurônio de disparar, o inibitório afasta, e, se a soma passa de um limiar, ele dispara um potencial de ação que viaja pelo axônio.

### Degrau 3: circuitos e populações

Um neurônio sozinho quase não diz nada; o que importa é o padrão de uma população de neurônios excitatórios e inibitórios conectados. É esse nível que o modelo de massa neural (Jansen-Rit) representa, e é o nível em que nasce o sinal que o EEG registra. O equilíbrio entre excitação e inibição (E/I) é a propriedade de circuito que o projeto quer modular.

### Degrau 4: regiões e o corpo

O sentimento não vem de uma região. Um manual aberto de neurociência comportamental lista vários contribuintes de estados emocionais ([OpenStax, Introduction to Behavioral Neuroscience, cap. 13.3](https://openstax.org/books/introduction-behavioral-neuroscience/pages/13-3-what-is-the-contribution-of-brain-structures-in-emotional-states)):

| Estrutura | O que o manual diz que ela faz |
| --- | --- |
| Tálamo | Recebe sinais do corpo (interocepção) e do mundo externo (exterocepção) e os repassa ao hipotálamo e à amígdala |
| Hipotálamo | Coordena respostas do corpo e psicológicas às demandas do ambiente, mantendo a homeostase |
| Amígdala | Forma associações entre estímulos neutros e eventos emocionalmente importantes; é descrita como necessária para o medo |
| Córtex cingulado anterior | Monitora fisiologia interna (batimento, respiração), dá significado conceitual às sensações do corpo e atribui valor a ações possíveis |
| Córtex orbitofrontal | Avalia a relevância de um estímulo para os objetivos e atribui rótulos emocionais a partir de resultados passados |
| Ínsula | Produz a consciência de sentimentos e emoções; integra sinais do corpo e do ambiente |

Interocepção é o monitoramento das condições internas do corpo, em contraste com a exterocepção, a percepção do ambiente externo; as duas contribuem para a emoção (mesma fonte). Isso explica por que sentimentos têm um componente corporal (coração, respiração, estômago): o cérebro está lendo o próprio corpo.

### Degrau 5: onde a ciência ainda discorda

A ideia clássica de um “sistema límbico” como o centro das emoções não se sustenta, segundo [LeDoux, "Evolution of human emotion: a view through fear"](https://pmc.ncbi.nlm.nih.gov/articles/PMC3600914): a amígdala tem vários núcleos com funções diferentes, e a pesquisa se deslocou para circuitos específicos, como os de defesa. LeDoux separa dois projetos: mapear circuitos que lidam com desafios de sobrevivência, que dá para estudar com comportamento, e entender o sentimento subjetivo, que ele considera difícil de medir em animais e mais acessível em humanos, onde o córtex pré-frontal e a linguagem influenciam a experiência. Em palavras simples: a ciência explica bem o caminho do sinal e os circuitos, e ainda não explica por que esse processamento é vivido como um sentimento. Por isso o projeto descreve atividade e sinais, e não promete “ler emoções”.

### Degrau 6: ponte para o seu projeto e o TCC

O executor simula o degrau 3 com parâmetros do degrau 2 (receptores) e gera um sinal comparável ao do EEG. Um decodificador de IA trabalha no caminho inverso: lê o sinal e estima o que o circuito está fazendo. Nos sistemas mais avançados, esse sinal vem de eletrodos dentro do córtex motor, e o que se decodifica é intenção de movimento ou de fala, não sentimento; a seção sobre IA e interfaces cerebrais mais abaixo mostra os números.

## Fundamentos para ler o resto

Esta seção explica, sem simplificar, o vocabulário e os métodos que os resumos abaixo usam. As definições gerais são conhecimento de manual de neurociência; os Guias 1 a 3 as ancoram em manuais abertos (OpenStax) onde havia página, e mGlu5, MRS e as faixas de Hz das ondas do EEG ainda não têm página de manual. Os números vêm dos artigos lidos e têm link.

### Da emoção à química

Um neurônio se comunica com outro numa sinapse: o primeiro libera uma substância, o neurotransmissor, que se liga a proteínas na superfície do segundo, os receptores. A mesma substância muda de efeito conforme o receptor e a região: o glutamato excita, o GABA inibe, e a dopamina e a serotonina modulam. Modular quer dizer ajustar o quanto um circuito responde, sem ser o sinal em si. É exatamente o que os parâmetros de ganho do modelo de massa neural fazem, e por isso o simulador usa neuromoduladores como controles.

Sentimentos não têm um mapeamento um para um com uma substância. A oxitocina, por exemplo, é um neuropeptídeo (uma cadeia curta de aminoácidos): age de forma mais lenta e difusa que o glutamato e o GABA, e seu efeito depende de contexto social, região e pessoa. A serotonina não é “o hormônio da felicidade” nem a dopamina “o da recompensa” em sentido simples; cada uma atua por vários tipos de receptor, em regiões diferentes, com efeitos que podem se opor. Por isso o executor trabalha com receptores por região, não com uma substância por emoção.

A oxitocina não está no atlas de [Hansen 2022](https://doi.org/10.1038/s41593-022-01186-3): ele cobre 19 receptores e transportadores em nove sistemas (dopamina, noradrenalina, serotonina, acetilcolina, glutamato, GABA, histamina, canabinoide e opioide). Então o simulador não a modela hoje. Não achei traçador de PET validado para o receptor de oxitocina em humanos (limite da minha busca, e não prova de que não exista; ver Guia 2); isso define se ela entra como extensão ou fica só como contexto teórico.

### Tipos de receptor e transportador

| Termo | O que é | Por que importa aqui |
| --- | --- | --- |
| Receptor ionotrópico | Canal que abre quando o transmissor se liga; efeito em milissegundos. O GABA-A é um exemplo | É o que dá a dinâmica rápida de excitação e inibição no modelo |
| Receptor metabotrópico | Não abre canal; dispara uma cascata dentro da célula (segundo mensageiro), mais lenta e modulatória. O mGlu5 e o 5-HT1A são exemplos | Ajusta a resposta do circuito, não liga e desliga |
| Transportador | Proteína que recapta o transmissor da sinapse. O transportador de serotonina (SERT) é o alvo dos antidepressivos do tipo SSRI | Mede o tom do sistema; muda com idade e condição |
| Autorreceptor | Receptor no próprio neurônio que libera o transmissor e freia essa liberação | O 5-HT1A funciona assim em parte; o resumo de Sublette 2026 o cita |

### Como cada dado é medido, e o que ele não diz

| Método | O que mede | O que não mede | Resolução |
| --- | --- | --- | --- |
| PET | Um traçador radioativo se liga a um receptor ou transportador específico; a imagem mostra quanto do alvo está disponível | Quanto transmissor é liberado, e o que a pessoa sente | Milímetros; minutos |
| MRS (espectroscopia por ressonância magnética) | Concentração de substâncias num bloco de tecido (o voxel de [Tan 2014](https://doi.org/10.1186/1866-1955-6-42) tinha 20 × 20 × 15 mm, 6 mL) | Se a substância está na sinapse ou dentro da célula, nem a atividade | Centímetros; minutos |
| EEG | Potencial elétrico no couro cabeludo, vindo de milhões de neurônios sincronizados | Neurotransmissor diretamente; fontes profundas são difíceis | Centímetros; milissegundos |

O GABA medido por MRS de forma comum se chama GABA+, porque inclui macromoléculas que aparecem no mesmo sinal ([Salsano 2025](https://doi.org/10.1016/j.neuroimage.2025.121635)). Glx é a soma de glutamato e glutamina, que a MRS comum não separa bem. A razão E/I (excitação sobre inibição) calculada a partir deles é uma convenção, não a medida direta do equilíbrio sináptico.

### Lendo “o mGlu5 é 17% maior em homens”

O estudo de [Smart 2019](https://doi.org/10.1007/s00259-018-4252-4) usou o traçador ABP688, que se liga ao receptor mGlu5, o receptor metabotrópico de glutamato tipo 5. A medida é o potencial de ligação (BPND), definido como a fração livre do traçador no tecido vezes a quantidade de receptores disponíveis dividida pela afinidade do traçador, e calculada em relação ao cerebelo, que serve de região de referência. Em 74 jovens saudáveis (25 homens, 49 mulheres), o BPND médio de todo o cérebro foi 17% maior nos homens.

O que isso diz: o sinal do traçador, normalizado pelo cerebelo, é maior nos homens. O que isso não diz: que os homens têm 17% mais glutamato, que sentem algo diferente, ou que o efeito seja o mesmo em outras idades. Um BPND maior pode vir de mais receptores disponíveis, de outra afinidade ou de menos ocupação por glutamato do próprio cérebro; o PET sozinho não separa essas causas. Os autores também dizem que isso pode ser uma fonte de variabilidade nos estudos com esse traçador, e que não houve relação com a fase do ciclo menstrual.

### Aperiódico, E/I e modelo de massa neural

O espectro de potência do EEG tem dois componentes: picos de oscilação (alfa, teta e outros) e um fundo que cai com a frequência, chamado componente aperiódico ou 1/f. A inclinação dessa queda foi proposta como índice do equilíbrio entre excitação e inibição ([Gao 2017](https://doi.org/10.1016/j.neuroimage.2017.06.078)), mas [Chakravarty 2025](https://doi.org/10.1038/s42003-025-09315-x) mostrou em simulação que ela não é um preditor confiável desse equilíbrio.

Um modelo de massa neural não simula neurônios um a um: representa populações (células piramidais, interneurônios excitatórios e inibitórios) por equações diferenciais e gera um sinal parecido com EEG. O modelo de Jansen-Rit é um modelo clássico de massa neural (a frase "o mais usado" não consta no texto de Coronel-Oliveros e foi retirada); seus ganhos excitatório e inibitório são os botões que [Coronel-Oliveros 2021](https://doi.org/10.1371/journal.pcbi.1008737) liga à neuromodulação.

### Estatística que aparece nos resumos

O d de Cohen mede a diferença entre dois grupos em unidades de desvio padrão; por convenção, 0,2 é pequeno, 0,5 médio e 0,8 grande. O Glu menor em idosos tem d = -0,82 ([Roalf 2020](https://doi.org/10.1016/j.neurobiolaging.2020.07.015)): a diferença é grande, mas é média de grupos, não diz nada sobre uma pessoa. O z-score do atlas de Hansen diz quanto uma região está acima ou abaixo da média do próprio mapa, então compara regiões entre si, não dá concentração absoluta. O valor de p diz quanto os dados seriam raros se não houvesse diferença, e depende muito do tamanho da amostra, por isso os resumos trazem sempre o n.

## IA, interfaces cerebrais e próteses (eixo do TCC)

Os sistemas mais avançados hoje leem a atividade de dezenas a centenas de neurônios no córtex motor e a convertem, com aprendizado de máquina, em texto, voz ou movimento; todos os resultados abaixo vêm de um participante por estudo, e nenhum decodifica sentimento. Esta seção é a primeira rodada do eixo do TCC; os papers foram lidos com o mesmo critério das outras seções (texto integral aberto, lido por trechos: resumo, participante, resultados principais e limitações).

### O que já foi demonstrado em humanos

| Estudo | O que foi feito | Resultado principal | Limite declarado |
| --- | --- | --- | --- |
| [Willett 2023](https://doi.org/10.1038/s41586-023-06377-x) | Quatro matrizes de microeletrodos (duas na área 6v, o córtex pré-motor ventral, e duas na área 44, parte da área de Broca) em uma pessoa com ELA que não fala de forma inteligível; os disparos neurais da fala tentada viram texto | Taxa de erro de palavras de 9,1% com vocabulário de 50 palavras e 23,8% com 125 mil; 62 palavras por minuto, 3,4 vezes o recorde anterior (a fala natural é de cerca de 160) | Um participante; vocabulário grande ainda com erro de quase um quarto das palavras |
| [Card 2024](https://doi.org/10.1056/NEJMoa2314132) | 256 eletrodos intracorticais no giro pré-central esquerdo de um homem de 45 anos com ELA; texto lido em voz sintetizada parecida com a voz anterior à doença | 99,6% de acurácia (50 palavras) no primeiro dia, após 30 minutos de dados; 90,2% com 125 mil palavras no segundo dia; 97,5% em conversas livres por mais de 248 horas ao longo de 8,4 meses | Um participante; estudo de caso |
| [Wairagkar 2025](https://doi.org/10.1038/s41586-025-09127-3) | 256 microeletrodos no giro pré-central ventral; a voz é sintetizada de forma instantânea, com retorno de áudio em circuito fechado, e o participante modula entonação e canta melodias curtas | Ouvintes leigos transcreveram a voz sintetizada com taxa de erro de palavras mediana de 43,75%, contra 96,43% da fala disartírica residual do participante | Um participante com ELA que ainda vocalizava de forma limitada |

O fio condutor para o TCC: em todos, o sinal é a atividade de disparo de neurônios do córtex motor, e a IA faz a tradução desse padrão para linguagem. Willett também relata dois fatos neurais que explicam por que funciona: a sintonia para articuladores da fala está misturada no espaço, de modo que uma região pequena do córtex basta, e a representação detalhada dos fonemas persiste anos após a paralisia.

### Neuralink: o que a empresa informou e o que ainda não é literatura revisada

O que sigo abaixo é comunicado da empresa e imprensa, não artigo revisado por pares, então serve de contexto e não de evidência no TCC até eu achar as publicações primárias.

- A Reuters relatou que a Neuralink tinha 21 participantes inscritos em testes no mundo, contra 12 em setembro, e que o implante vem sendo testado em pessoas com lesão medular, que o usam para cursor, jogos e navegação ([Reuters via Yahoo](https://www.yahoo.com/news/articles/elon-musks-neuralink-says-21-183038116.html)).
- A empresa diz que alguns participantes passaram de 10 bits por segundo, comparado a 8 a 10 bits por segundo de um mouse em pessoas sem limitação motora, e que abriu um ensaio de fala chamado VOICE ([resumo na imprensa](https://mezha.ua/en/news/neuralink-telepathy-2-years-of-tests-308110/)).
- Depois das primeiras cirurgias houve mudanças no implante e no procedimento para reduzir a perda de sinal por deslocamento dos fios-eletrodo ([mesmo resumo](https://mezha.ua/en/news/neuralink-telepathy-2-years-of-tests-308110/amp/)); a imprensa médica descreve que a equipe compensou parte disso alterando os algoritmos de processamento de sinal, o que mostra a dificuldade de manter registros estáveis por muito tempo ([MDLinx](https://www.mdlinx.com/article/new-neuro-tech-lets-patients-type-talk-and-game-with-only-their-thoughts-early-trial-results-and/2EXSH3FUkrYWGBa5e9vspP)).
- No Reino Unido, sete pacientes foram operados entre outubro e dezembro de 2025 no estudo GB-PRIME, para avaliar segurança e funcionamento ([UCLH](https://www.uclh.nhs.uk/news/seven-gb-prime-patients-now-participating-neuralink-trial)).

Para comparar com a academia: os sistemas de fala acima usam o mesmo tipo de sinal, disparos de córtex motor por matrizes de microeletrodos, e têm artigos com taxas de erro medidas. Próximo passo para o TCC: achar o que a Neuralink publicou em revista ou em documento técnico e comparar métricas na mesma unidade.

### IA para disfunções cerebrais, além de próteses

A revisão de [Oganesian 2024](https://doi.org/10.1038/s44222-024-00177-2) trata de interfaces para transtornos neuropsiquiátricos: a ideia é decodificar o estado dos sintomas a partir da atividade cerebral e usar isso como retorno para personalizar, em circuito fechado, a estimulação cerebral profunda, porque a resposta ao tratamento varia muito entre pessoas e ao longo do tempo. A revisão discute biomarcadores neurais, escolha do local de estimulação e estratégias de circuito fechado, e aponta como limite que muitos dispositivos não registram a rede inteira, o que dificulta achar biomarcadores. A revisão de [Merk 2022](https://doi.org/10.1016/j.expneurol.2022.113993) é sobre aprendizado de máquina para decodificar estados cerebrais em estimulação profunda adaptativa: cobre extração de características do sinal, modelos comuns e boas práticas de treino e teste para que o resultado generalize em clínica, e lista quatro ingredientes para chegar à prática: equipes multidisciplinares, bases de dados públicas, algoritmos abertos e colaboração internacional.

### Onde o simulador entra (proposta minha)

Um decodificador precisa de dados com verdade conhecida para ser testado, e dados humanos invasivos são raros e caros. Um simulador neuroquímico que gera sinais sintéticos com parâmetros controlados (por exemplo, mais ou menos inibição) permitiria testar se um decodificador consegue recuperar esse parâmetro e quanto de ruído ele tolera. Essa é uma hipótese de trabalho, não um resultado; o que precisa ser verificado é se os sinais sintéticos de um modelo de massa neural são realistas o bastante para esse teste, e a literatura abaixo ajuda a delimitar isso.

Lidos por trechos em 31/12 (ver Guia 5): [Livezey 2020](https://doi.org/10.1093/bib/bbaa355) (aprendizado profundo para decodificação neural em várias arquiteturas e modalidades) e [Guetschel 2024](https://doi.org/10.1088/1741-2552/ad8962) (aprendizado de representação profunda em BCI). A leitura em texto integral segue como lacuna.

## Descobertas até agora

A base normativa e os modelos existem; a validação por EEG é o ponto frágil. O atlas de [Hansen 2022](https://doi.org/10.1038/s41593-022-01186-3) reúne PET de 1.238 saudáveis em 19 receptores e transportadores, em 100 regiões corticais, com densidades relativas (z-score), não absolutas. Ele não separa idade nem sexo; o atlas é cerebral inteiro em 3D, mas as análises do artigo e a matriz usada (100 regiões corticais) são só do córtex, porque os traçadores de PET diferem entre córtex e subcórtex. Isso define o que o executor pode afirmar: padrão relativo entre regiões.

O molde de neuromodulação vem de [Coronel-Oliveros 2021](https://doi.org/10.1371/journal.pcbi.1008737): Jansen-Rit em 90 regiões com ganho excitatório α, ganho inibitório β e inclinação r0; o ganho inibitório muda integração e segregação. Dois botões e um resultado visível servem de base para a camada didática. [Shine 2021](https://doi.org/10.1038/s41593-021-00824-6) (não lido na íntegra) dá o mapeamento teórico e tem uma correção publicada que ainda não abri.

A inclinação aperiódica do EEG foi proposta como índice de excitação/inibição por [Gao 2017](https://doi.org/10.1016/j.neuroimage.2017.06.078) (preprint bioRxiv 2016 lido por trechos; propõe, por simulação e com dados publicados de rato e macaco, que a inclinação na faixa de 30 a 50 Hz estima a razão E/I; a anestesia com propofol deixou o espectro mais inclinado). [Chakravarty 2025](https://doi.org/10.1038/s42003-025-09315-x) a testou em redes simuladas e concluiu que ela não é preditor confiável de E/I. [Martínez-Cañada 2023](https://doi.org/10.1002/dad2.12477) mostra a alternativa: calibrar um modelo de rede contra as inclinações, o que é inferência dependente de modelo. A inclinação também muda com o estado de vigilância, em camundongos e em humanos; nos humanos (n = 160, EEG de repouso) os estados são de vigília classificados pelo EEG, não estágios de sono ([Østergaard 2024](https://doi.org/10.1371/journal.pone.0301406), texto completo). Decisão: o executor não trata a inclinação como verdade de E/I.

## Condições

Nenhuma condição tem assinatura química consolidada; o executor deve carregar hipóteses concorrentes marcadas, não um valor único.

| Condição | O que a literatura mostra | Fonte |
| --- | --- | --- |
| Autismo | GABA e NAA menores por MRS, mais marcados em crianças e regiões límbicas; Glu/Glx: Thomson 2024 não acha diferença geral e Du 2023 (só resumo) acha mudanças por região, nos dois sentidos (ver Rodada 12). Rodada 5: em 7 T, 33 adultos com autismo e 52 controles, glutamina maior no tálamo e na junção têmpor-parietal direita, sem efeito na razão Glu/GABA (Kubota 2025) | [Thomson 2024](https://doi.org/10.1016/j.neubiorev.2024.105728); [Du 2023](https://doi.org/10.1038/s41380-023-02079-y) (não lido na íntegra) |
| Síndrome de Down | No EEG humano de crianças pequenas, inclinação aperiódica menor (n=29); em camundongos, hipótese de excesso de inibição GABAérgica. Os dois apontam em direções opostas se a inclinação indexasse E/I. Rodada 5: sem PET ou MRS de GABA em humanos achados; MRS de Glx no hipocampo sem diferença (Tan 2014, 46 contra 39); ensaio de fase II com basmisanil chegou ao alvo no EEG, mas sem benefício no desfecho principal (Goeldner 2022) | [Geiger 2024](https://doi.org/10.1016/j.nbd.2024.106643); [Zorrilla de San Martín 2018](https://doi.org/10.1016/j.freeradbiomed.2017.10.002) (não lido na íntegra) |
| Bipolaridade | Glx e glutamina elevados em estudos de MRS; evidência de EEG aperiódico limitada demais para síntese. Rodada 5: dopamina mista (Ashok 2017: D2/3 em mania inconsistente, DAT em depressão bipolar conflitante); PDE10A estriatal menor no bipolar I (Sano 2024, 25 contra 27, sem separar por humor) | [Zhang 2026](https://doi.org/10.1016/j.ajp.2026.105238) (não lido na íntegra); [Le 2026](https://doi.org/10.1111/pcn.70143) (não lido na íntegra) |
| Borderline | Sem assinatura clara; 5-HT1A alto parece ligado ao humor; mGlu5 frontolímbico maior em 18 pacientes (preliminar) | [Sublette 2026](https://doi.org/10.1016/j.jpsychires.2026.05.028); [Davis 2025](https://doi.org/10.1016/j.bpsc.2024.11.014) (Davis: texto aberto, lido por trechos; Sublette: só o resumo) |

### Leituras desta rodada (texto aberto, lido por trechos, salvo onde indicado)

**Síndrome de Down.** [Tan 2014](https://doi.org/10.1186/1866-1955-6-42) mediu o glutamato-glutamina (Glx) do hipocampo por MRS em 46 adultos com Down (35 sem demência, 11 com) e 39 controles, e não achou diferença; os autores calculam que seriam necessários 6.257 participantes para 80% de poder de detectar uma. [Goeldner 2022](https://doi.org/10.1186/s11689-022-09418-0) testou, em ensaio fase II, um modulador negativo do receptor GABA-A α5 (basmisanil) em pessoas com Down: o EEG mostrou engajamento do alvo (mais potência perto de 4 Hz, menos perto de 20 Hz), mas a resposta no desfecho principal foi parecida entre placebo (29%), dose baixa (20%) e dose alta (25%), sem diferença nos desfechos secundários. Leitura para o executor: a hipótese de excesso de inibição não virou benefício clínico, e o EEG humano de [Geiger 2024](https://doi.org/10.1016/j.nbd.2024.106643) aponta para o outro lado; as duas hipóteses ficam marcadas, nenhuma como verdade.

**Borderline, PET.** [Davis 2025](https://doi.org/10.1016/j.bpsc.2024.11.014) comparou 18 pessoas com borderline, 18 saudáveis e 18 com depressão maior, pareados (os critérios de pareamento não constam no que tenho): a disponibilidade de mGlu5 frontolímbica foi 18,4% maior que nos saudáveis (d = 0,84) e 15,2% maior que na depressão (d = 0,69). Os autores chamam o resultado de preliminar por causa da amostra. [Sublette 2026](https://doi.org/10.1016/j.jpsychires.2026.05.028) (só o resumo estava disponível) comparou 21 pessoas com transtorno de humor e borderline, 63 com transtorno de humor sem borderline e 27 saudáveis: a ligação ao receptor 5-HT1A foi maior no grupo com transtorno de humor, atribuída ao transtorno de humor e não ao borderline.

**Borderline, EEG.** [Deiber 2023](https://doi.org/10.1007/s10548-023-01005-3) registrou EEG de alta densidade em 16 pessoas com borderline e 16 controles: potência global parecida, com alfa relativa menor e delta maior em eletrodos parietais (análise exploratória) e microestados alterados; a amostra de pacientes era quase toda feminina. A revisão de [Chmiel 2025](https://doi.org/10.3390/ijms26178230), com 24 estudos (publicados de 1998 a 2023), aponta um padrão de hiperarousal crônico (menos potência alfa e mais atividade de ondas lentas) e dificuldade de alternar entre estados de vigilância, com assimetria frontal variável e muita heterogeneidade de métodos (lido por trechos, texto completo). A revisão narrativa de [Giannoulis 2025](https://doi.org/10.3390/biomedicines13071783), com 112 estudos, vê hiperconectividade do precuneus como o padrão mais estável e aponta divergência entre estudos sobre dopamina.

**Bipolaridade, PET.** [Sano 2024](https://doi.org/10.1038/s41398-024-03107-3) (texto completo conferido no PDF em 31/12: r = −0,546, P = 0,007, Bonferroni para 3 regiões; os autores dizem que o número de pacientes por estado de humor foi insuficiente para uma análise rigorosa) usou PET com um ligante da fosfodiesterase 10A (PDE10A), enzima ligada à sinalização da dopamina, em 25 pessoas com bipolar I e 27 controles: a disponibilidade estriatal foi menor nas sub-regiões executiva (P = 0,005) e sensoriomotora (P = 0,017), e a menor disponibilidade executiva se associou a mais episódios de humor (r = -0,546). Os autores não conseguiram separar por estado de humor. A busca por PET de receptor de dopamina em bipolar devolveu só revisões e um estudo de transportador de dopamina ([Anand 2011](https://doi.org/10.1111/j.1399-5618.2011.00936.x), não aberto); não há ainda um valor de receptor D2 para usar no modelo.

## Sexo e fases da vida

Há diferenças de sexo e de idade em vários sistemas, mas cada estudo cobre um receptor, uma região e uma faixa etária; não existe um atlas único por sexo e idade. O executor deve tratar sexo e idade como moduladores com incerteza, não como dois perfis fixos.

| Sistema | O que o estudo mostra | Amostra | Leitura |
| --- | --- | --- | --- |
| mGlu5 (PET) | Ligação 17% maior em homens (pré-frontal p<0,01, estriado p<0,001, hipocampo p<0,05); sem relação com fase menstrual. [Smart 2019](https://doi.org/10.1007/s00259-018-4252-4) | 74 jovens saudáveis (25 homens, 49 mulheres, 20 ± 3 anos) | texto completo no PMC, lido na auditoria de 31/12 (uma versão anterior deste caderno dizia texto aberto, o que não foi confirmado) |
| GABA cortical por MRS (voxel frontal quando disponível, outro voxel cortical nos demais estudos; o modelo só frontal é parecido) | Sobe rápido no início da vida, platô da adolescência à meia-idade, queda gradual a partir de cerca de 40 anos; 8 conjuntos de dados, todos transversais, só 3 com participantes idosos. Rodada 5: num único voxel parietal posterior de 86 pessoas (31 crianças, 22 adolescentes, 33 adultos), GABA+ e Glx caem de forma acentuada na infância e depois ficam estáveis ([Thomson 2024](https://doi.org/10.1093/cercor/bhae046), lido por trechos). Fonte da primeira frase: [Porges 2021](https://doi.org/10.7554/eLife.62575) | 8 conjuntos de dados integrados | preprint bioRxiv 2020, texto completo lido por trechos |
| Glutamato (MRS) | Glu menor em idosos (d = -0,82), Glu+Gln menor (d = -0,51), glutamina maior (d = 0,43); a técnica de MRS muda o tamanho do efeito. [Roalf 2020](https://doi.org/10.1016/j.neurobiolaging.2020.07.015) | 589 adultos | texto aberto, lido por trechos |
| GABA+, Glx e razão E/I (córtex calcarino) | GABA+ e Glx caem com a idade, e a razão E/I cai junto; valores corrigidos por composição de tecido. [Salsano 2025](https://doi.org/10.1016/j.neuroimage.2025.121635) | 187 adultos de 19 a 79 anos | texto aberto, lido por trechos |
| Serotonina (PET) | Queda com a idade: efeito grande em 5-HT2A, moderado no transportador, pequeno em 5-HT1A. [Karrer 2019](https://doi.org/10.1016/j.neurobiolaging.2019.03.021) | 31 estudos, 1.087 adultos | texto aberto, lido por trechos |
| Dopamina D2-like, 5-HT1A e transportador, mu-opioide | Diferenças de sexo relatadas, com resultados nem sempre concordantes. [Kaasinen 2001](https://doi.org/10.1176/appi.ajp.158.2.308), [Jovanovic 2008](https://doi.org/10.1016/j.neuroimage.2007.10.016), [Zubieta 1999](https://doi.org/10.1176/ajp.156.6.842) | não abri | resumo apenas |

Duas ressalvas que valem para tudo acima. O GABA medido por MRS inclui macromoléculas, e a composição do tecido no voxel muda com a idade, então a queda de GABA com a idade depende da correção aplicada. E o Roalf 2020 mostra que a escolha da técnica de MRS altera o tamanho do efeito do glutamato.

## Decisões de design (propostas)

O executor e a demo compartilham um núcleo; o que muda é quanto dele fica à vista. Estas são propostas minhas a partir da literatura, ainda não validadas por você.

1. **Núcleo:** um modelo de massa neural por região (Jansen-Rit), com ganho excitatório, ganho inibitório e inclinação do filtro modulados pelas densidades de receptor do atlas de [Hansen 2022](https://doi.org/10.1038/s41593-022-01186-3), seguindo o desenho de [Coronel-Oliveros 2021](https://doi.org/10.1371/journal.pcbi.1008737).
2. **Incerteza em todo parâmetro:** cada valor carrega média, intervalo e um rótulo de evidência (lido na íntegra, só resumo, hipótese).
3. **Sem verdade de E/I pelo EEG:** a inclinação aperiódica entra como saída comparável, não como medida validada de excitação e inibição ([Chakravarty 2025](https://doi.org/10.1038/s42003-025-09315-x)).
4. **Hipóteses concorrentes por condição:** em Down, por exemplo, excesso de inibição e excitação relativa maior coexistem como cenários selecionáveis.
5. **Camada didática:** dois a quatro controles (excitação, inibição, um ou dois neuromoduladores), saída visual simples e a frase de evidência ao lado de cada controle, sobre o mesmo núcleo.
6. **Fase 3:** comparar os seus sinais com referência gravada no mesmo aparelho e protocolo; o número mínimo de controles que eu havia anotado não tem fonte confirmada, então não o fixo ainda. Com uma pessoa só, o resultado é descritivo, não um diagnóstico.

## Rodadas 5 e 6: lacunas atacadas (2026-12-30)

Cada item diz como o paper foi lido: **texto aberto, lido por trechos** (abri o texto integral e li resumo, amostra, resultados principais e limites, não cada seção) ou **só resumo**. Números marcados só com resumo devem ser conferidos no paper antes de ir para o TCC.

### Bipolar: dopamina e equilíbrio E/I

- [Ashok 2017](https://doi.org/10.1038/mp.2017.16) (revisão sistemática; texto aberto, lido por trechos) reúne a evidência dopaminérgica no bipolar. Na mania, o D2/3 estriatal aparece aumentado na mania psicótica (traçador que também liga 5-HT2, precisa de replicação); um estudo em mania sem psicose (Yatham, citado pela revisão) não achou diferença de D2, e os autores concluem hiperdopaminergia na mania, e o aumento de D2/3 em tecido post-mortem é limitado por fase da doença e medicação. No estado eutímico, o transportador de dopamina (DAT) aparece aumentado em eutímicos sem medicação (Chang) e diminuído num grupo misto eutímico mais deprimido (Anand); na depressão bipolar o DAT é inconsistente (um estudo com aumento; os que misturaram eutímicos e deprimidos, com redução). Resposta à lacuna “PET de D2 em bipolar”: não há um valor único utilizável; o executor deve tratar a dopamina no bipolar como hipótese com incerteza, não como parâmetro fixo.
- [Tseng 2024](https://doi.org/10.1017/S0033291724001326) (só resumo): 34 pacientes eutímicos e 55 controles, MRS; razão Glx/GABA maior no cingulado posterior (p = 0,002 para Glx), puxada por Glx mais alto (p = 0,002). Vai na mesma direção do achado de Glx elevado que o caderno já tinha.

### Autismo: a direção do glutamato

- [Du 2023](https://doi.org/10.1038/s41380-023-02079-y) (meta-análise; só resumo): GABA e NAA menores no córtex frontal, glutamato aumentado no córtex pré-frontal; idade modifica o efeito para alguns metabólitos.
- [Thomson 2024](https://doi.org/10.1016/j.neubiorev.2024.105728) (já lido): GABA e NAA menores, mais marcado em crianças e em regiões límbicas.
- [Kubota 2025](https://doi.org/10.1038/s41380-025-03440-z) (texto completo, PDF lido em 31/12): 7 T, 33 adultos com autismo e 52 controles; correção de Bonferroni para as 3 regiões (ACC, tálamo, TPJ direita), sem efeito de diagnóstico em Glu nem em GABA; glutamina maior no tálamo (p = 0,008) e na junção têmporo-parietal direita (p = 0,006), sem efeito de diagnóstico na razão Glu/GABA. Os autores falam, de forma presumida, em ciclo glutamina-glutamato aumentado.
- Leitura: a divergência aparente sobre glutamato some em parte quando se separa região, idade e se o método distingue glutamato de glutamina. O que se sustenta em mais de um estudo é GABA/NAA menores; a direção do glutamato depende de região e método.

### O que a MRS pode e não pode dizer sobre E/I

- [Steel 2020](https://doi.org/10.1016/j.neuroimage.2020.117112) (texto aberto, lido por trechos): 220 pessoas em 19 centros; GABA+ e Glx correlacionam (R = 0,52), e a correlação cai quando se controla NAA e creatina, então parte dela reflete metabolismo regional.
- [Rideaux 2022](https://doi.org/10.1016/j.neuroimage.2022.119273) (texto aberto, lido por trechos): 193 adultos em 7 T. Não houve razão comum GABA+/Glx no pré-frontal; houve razão comum GABA+/glutamato no pré-frontal e no occipital (o que acontece com Glx no occipital eu não conferi). Os autores concluem que GABA+ e glutamato medem E/I de forma mais confiável que o Glx. Ressalva: uma razão estática de concentrações não é o equilíbrio funcional medido por eletrofisiologia.

### Down em humanos

Na minha busca, o que há em pessoas é MRS, amostras de líquor e tecido post-mortem; não achei PET de receptor GABA nem MRS de GABA em Down. A hipótese de excesso de inibição continua apoiada só em camundongo.

- [Lin 2016](https://doi.org/10.1016/j.nicl.2016.06.001) (nível de leitura não registrado): 22 adultos com Down e 15 controles, cingulado posterior. NAA e Glx menores apenas nos que têm demência; mioinositol (marcador glial) maior em todos os participantes com Down.
- [Dekker 2017](https://doi.org/10.1016/j.dadm.2017.11.001) (nível de leitura não registrado): tecido post-mortem de apenas 4 pessoas com Down sem Alzheimer, 17 com Down e Alzheimer, 11 com Alzheimer precoce e 10 controles; o metabolito de noradrenalina MHPG estava menor em Down contra controles. Amostra mínima.
- [Belbin 2020](https://doi.org/10.1186/s13024-020-00398-0) (nível de leitura não registrado): NPTX2 no líquor, marcador de circuito inibitório, menor em Down contra controles (34 controles).

### Hormonais, menopausa e ciclo

A busca por PET por fase do ciclo e por estradiol devolveu sobretudo estudos animais e revisões narrativas. A revisão [Menopause and Mental Health](https://doi.org/10.1007/s12325-025-03427-w) (texto aberto, lido por trechos) afirma que o estradiol modula a serotonina e que a progesterona vira alopregnanolona, que age no receptor GABA; é uma revisão narrativa, não um dado de receptor em humanos. Lacuna parcialmente aberta: falta PET humano por fase hormonal.

### Borderline: atualização

[Sublette 2026](https://doi.org/10.1016/j.jpsychires.2026.05.028) (só resumo; o texto integral voltou vazio da base): 5-HT1A por PET com [11C]WAY-100635 em transtornos de humor com borderline (n = 21), sem borderline (n = 63) e controles (n = 27). A ligação mais alta se associa ao transtorno de humor, não ao borderline.

### Estresse e arousal em modelos

- [Lehue 2025](https://doi.org/10.1371/journal.pcbi.1012852) [Aviso: o Crossref lista uma nova versão deste artigo, de 4 de nov. de 2025; li uma versão que pode ser anterior e não sei o que mudou, então confira os detalhes abaixo no texto atual antes de usá-los.] (texto aberto, lido por trechos): modelo de Wilson-Cowan de cérebro inteiro, com conectoma empírico e mapa heterogêneo de receptividade; a acetilcolina entra como acoplamento e a noradrenalina como inclinação entrada-saída (ganho). Dados de EEG-fMRI do sono: o conjunto tem 71 participantes, mas a análise usa N = 15 com todos os estágios (W, N1, N2, N3); versão lida: preprint de fev. de 2025. Ponto de design: noradrenalina como ganho e acetilcolina como acoplamento é um modelo já usado que o executor pode copiar para estados de arousal.
- [Munn 2021](https://doi.org/10.1038/s41467-021-26268-x) (texto aberto, ainda não lido em profundidade; só o que o resumo e a abertura do texto dão): o sistema de arousal ascendente (locus coeruleus e proséncefalo basal) modula o ganho neural cortical e a paisagem de energia de baixa dimensão, em fMRI de meditadores. Detalhes de método e números ficam para leitura antes de usar.

### Hormonais: pendente

Oxitocina, traçador de PET: nas buscas que fiz achei poucos estudos, e os traçadores cerebrais testados falharam em animais. [Vidal 2017](https://doi.org/10.1016/j.nucmedbio.2017.07.008) concluiu que o [11C]PF-3274167 não serve para o cérebro de rato, e [Marzano 2017](https://doi.org/10.1002/jlcr.3535) concluiu o mesmo para traçadores da GSK em porco (ambos só resumo). O que apareceu mais recente é de tumor de mama, não cérebro. Isso não prova que nenhum traçador exista hoje, só que não achei um validado em cérebro humano.

### Eixo do TCC: leituras novas

- [Livezey 2020](https://doi.org/10.1093/bib/bbaa355) (revisão; versão arXiv v1 de maio de 2020, lida por trechos em 31/12): cobre redes feedforward, CNN, RNN (LSTM, GRU) e outras; entradas desde disparos neurais até fMRI; diz que aprendizado profundo tem superado métodos lineares, mas não dá números. Limites declarados: poucos dados, interpretabilidade, mudança do sinal entre dias (por exemplo, pequeno deslocamento do eletrodo) e custo computacional em tempo real.
- [Guetschel 2024](https://doi.org/10.1088/1741-2552/ad8962) (revisão; mesma forma de leitura): 81 artigos sobre aprendizado de representação profunda em EEG; a maioria usa transfer learning; não há benchmark padrão nem modelo de fundação adotado pela comunidade. O resumo diz 31 artigos com autoencoders, mas o método diz 34; usar o número com cautela.
- [Pun 2024](https://doi.org/10.1038/s42003-024-06784-4) (preprint do bioRxiv, março de 2024; lido por trechos em 31/12): o desempenho de iBCI se degrada quando a relação entre intenção e atividade neural muda; propõe uma medida de instabilidade sem rótulos de intenção, testada com 2 participantes (r = 0,93 e 0,72); serve para decidir quando recalibrar, não propõe decodificador mais robusto.
- **Neuralink:** a busca no OpenAlex achou comentarios, visões gerais e ética ([Lavazza 2025](https://doi.org/10.3389/fhumd.2025.1553905), análise conceitual lida por trechos (ensaio registrado só em 21/05/2024); [Drew 2024, Nature, notícia](https://doi.org/10.1038/d41586-024-00304-4)), e não um relatório primário revisado por pares dos resultados do ensaio. Os números de desempenho da empresa continuam sendo informação da empresa.

## Rodada 6 (2026-12-30, parte 2): infância, ciclo hormonal e fundamentos

### Infância e adolescência: GABA e glutamato ao longo da idade

- [Thomson 2024, Cerebral Cortex](https://doi.org/10.1093/cercor/bhae046) (texto aberto, lido por trechos): 1H-MRS de um único voxel parietal posterior, 86 participantes com dados úteis (31 crianças, 22 adolescentes, 33 adultos). GABA+ e Glx caem de forma acentuada ao longo da infância e ficam mais estáveis no início da vida adulta; creatina e colina totais sobem; NAA e mioinositol ficam relativamente estáveis. GABA+ correlacionou positivamente com memória de reconhecimento. O texto diz que o sexo não teve efeito significativo em nenhum metabolito, exceto colina total. Limites que o próprio artigo declara: valores corrigidos com parâmetros de referência de adultos (relaxação, água, macromoléculas), que podem não valer em crianças, e uma única região. Para o executor: serve como curva normativa de referência de uma região (parietal), não do cérebro todo.
- [McKeon 2024](https://doi.org/10.1016/j.pneurobio.2024.102695) (preprint, lido por trechos): a maturação do córtex pré-frontal na adolescência é proposta como período crítico em que o equilíbrio entre excitação glutamatérgica e inibição GABAérgica se reorganiza. Auditoria de 31/12: é um estudo medido (7 T MRS + EEG, N = 164, 10 a 32 anos), não só hipótese; coorte longitudinal, 283 sessões; menos atividade espontânea e mais SNR cortical com a idade, ligados a glutamato no DLPFC e a Glu/GABA mais equilibrado; são associações, não testes causais.
- [Saleh 2024](https://doi.org/10.1002/aur.3253) (só título e início do resumo): GABA e glutamato no córtex temporal de crianças autistas; resultado não lido.

### Ciclo menstrual e sexo

A busca por PET de dopamina ou serotonina por sexo em adultos saudáveis voltou com zero resultados no PubMed (consulta restritiva demais, então isso não mostra ausência de estudos). A de ciclo menstrual foi mal interpretada pelo PubMed (o OR juntou termos soltos) e devolveu sobretudo trabalhos sem relação, como co-liberação de dopamina e GABA em animais; o único item útil foi uma revisão sistemática de neuroimagem em transtorno disfórico pré-menstrual ([Dubol 2021](https://doi.org/10.1016/j.yfrne.2020.100838), só resumo). Lacuna aberta: refazer com consulta mais simples. Por ora, as diferenças por sexo no simulador continuam apoiadas em Smart 2019 (mGlu5) e Karrer 2019 (serotonina), e as por fase hormonal em revisões narrativas.

### Fundamentos: soma de potenciais sinápticos

Um capítulo aberto, [Synapses, Neurotransmitter Receptors (cap. 4, Summation of Synaptic Potentials)](https://uw.pressbooks.pub/synapses/chapter/summation-of-synaptic-potentials/), cobre o que eu antes só tinha como conhecimento geral. Resumo do que a página diz: um potencial sináptico único costuma ter menos de 1 mV, então muitas entradas precisam somar para chegar ao limiar. A soma temporal ocorre quando disparos repetidos de uma mesma entrada chegam antes de o potencial anterior decair. A soma espacial ocorre quando entradas de sinapses diferentes chegam ao mesmo tempo e se combinam. Potenciais inibitórios podem cancelar total ou parcialmente os excitatórios. Os potenciais enfraquecem com a distância até a zona de disparo (constante de comprimento). Limite da fonte: a página não dá título de livro, autores nem licença, então serve como apoio didático, não como referência formal do TCC; para o TCC, citar o capítulo correspondente de um livro-texto como o Purves (cap. 7, secoes “Excitatory and Inhibitory Postsynaptic Potentials” e “Summation of Synaptic Potentials”, cujo texto eu ainda não abri; só vi o sumário).

### Shine 2021: aviso de correção

O Crossref lista [um “Author Correction”](https://doi.org/10.1038/s41593-021-00891-9) de 21 de junho de 2021 para o artigo original (DOI 10.1038/s41593-021-00824-6), mas o registro não diz o que foi corrigido. O texto do aviso ainda não foi lido (a tentativa na Europe PMC bateu em limite de acesso). Até lá, números do Shine 2021 ficam como “conferir”.

## Lacunas e próximas rodadas

- [ ] PET de receptor de dopamina em bipolar (a busca devolveu revisões e um estudo de transportador)
- [ ] Estresse e excitação: nenhum modelo de neurotransmissor por estado foi escolhido
- [ ] Autismo: Thomson 2024 (sem diferença geral de Glu/Glx) e Du 2023 (por região, só resumo) não são um desacordo de sinal; o texto de Du é fechado e fica no nível de resumo
- [ ] Down em humanos por PET ou MRS robusta (hoje só EEG e um estudo de Glx nulo)
- [ ] Menopausa, puberdade e ciclo hormonal por receptor
- [ ] Abrir a correção publicada do Shine 2021 e a nova versão do Coronel-Oliveros 2021 antes de usar números deles
- [ ] Achar fonte para a ressalva de que MRS estática não indexa E/I
- [ ] Ler Dalla Porta 2026 (hoje só conheço por comunicado)
- [ ] Abrir os estudos de sexo em PET de dopamina, 5-HT1A e opioide, hoje só em resumo

* [ ] Fundamentos: parcialmente resolvido nos Guias 1 e 2 (manuais OpenStax cobrem neurônio, sinapse, neurotransmissores, hormônios, oxitocina e medo); ainda sem página de livro-texto aberto para mGlu5, para MRS e para as faixas de Hz de alfa, teta e delta
* [ ] TCC: Livezey e Guetschel só foram lidos pelo resumo e precisam de leitura em texto; ainda não achei publicação primária da Neuralink em revista ou documento técnico; confirmar se existe traçador de PET para receptor de oxitocina; ampliar a busca de próteses (Guia 5: só Flesher 2021 lido em texto, e amputados só por resumo)
* [ ] TCC: conferir os números de Willett 2023, Card 2024 e Wairagkar 2025 contra o texto dos artigos antes de citar no trabalho

## Fontes

Dezessete artigos tiveram o texto integral aberto. Os sete da primeira metade da lista foram lidos com mais profundidade; nos demais li o resumo e trechos (amostra, métodos principais e limites), não cada seção: Hansen 2022, Chakravarty 2025, Coronel-Oliveros 2021, Thomson 2024 (autismo), Martínez-Cañada 2023, Geiger 2024, Karrer 2019, Porges 2021, Roalf 2020, Salsano 2025, Tan 2014, Goeldner 2022, Davis 2025, Deiber 2023, Chmiel 2025, Giannoulis 2025 e Sano 2024. Os DOIs citados no caderno foram conferidos contra o registro e nenhum aparece como retratado.

Continuam só em resumo ou registro, e estão marcados assim onde aparecem: Smart 2019 (o registro anterior dizia texto aberto, e os Guias 2 e 3 registram só o resumo; trate como só resumo até conferir), Shine 2021 (tem correção publicada), Du 2023, Zhang 2026, Simmonite 2023, Sublette 2026 (texto integral não vinha na base), Zorrilla de San Martín 2018, Le 2026, Kaasinen 2001, Jovanovic 2008, Zubieta 1999, Patkee 2021, Dalla Porta 2026, Teng 2025. O Coronel-Oliveros 2021 tem uma nova versão publicada que ainda não abri.

## Log de rodadas

**Guias de aprofundamento (30/12/2026).** Cinco documentos separados (mais dois depois, citados no fim deste parágrafo) explicam e aprofundam o caderno, com analogias marcadas como minhas, testes e gabaritos: [Guia 1, do neurônio ao sentimento](01-guia-neuronio-ao-sentimento.md); [Guia 2, neurotransmissores, hormônios e receptores](02-guia-neurotransmissores-hormonios-receptores.md); [Guia 3, como medir o cérebro](03-guia-como-medir-o-cerebro.md); [Guia 4, autismo, Down, bipolaridade e borderline](04-guia-condicoes-e-nivel-de-evidencia.md); [Guia 5, IA e interfaces cérebro-computador](05-guia-ia-e-interfaces-cerebro-computador.md); depois vieram o [Guia 6, revisão e mapa dos guias](06-revisao-fase1-v2.md) e o [Guia 7, o modelo e seus limites](07-guia-o-modelo-e-seus-limites.md). Novas fontes que entraram só no Guia 5, ainda não neste caderno: Flesher 2021 (prótese de braço por BCI, lido por trechos), Bouton 2016 (só metadados), Hargrove 2017, Savitz 2025 e Okorokova 2018 (próteses de amputado, só resumo). Estado em 30/12/2026: as tabelas de Condições e de Sexo e a lista de Lacunas foram atualizadas com as Rodadas 5 e 6; a lista de Fontes ainda não tem uma linha para cada artigo que entrou só nos Guias 4 e 5.

| Data | Rodada | O que entrou |
| --- | --- | --- |
| 2026-12-30 | 3 | Leitura integral de Down, borderline (PET e EEG), bipolar (PDE10A), sexo em mGlu5, GABA e glutamato ao longo da vida; caderno criado |
| 2026-12-30 | 2 | Leitura integral de Hansen, Chakravarty, Coronel-Oliveros, Thomson, Martínez-Cañada, Geiger e Karrer; conflito Down humano contra camundongo; correção de três referências erradas |
| 2026-12-30 | 1 | Primeira revisão da literatura, só com resumos |

**Rodada 4 (2026-12-30):** capítulo de fundamentos (do tecido à sensação) com manuais abertos, seção de IA, interfaces cerebrais e próteses para o TCC, e correção de duas citações do capítulo de fundamentos que não tinham página aberta por trás.

## Rodada 7 (2026-12-30): lacunas de verificação

- **Shine 2021, correção.** A página da Nature para o [Author Correction](https://doi.org/10.1038/s41593-021-00891-9) diz que faltavam o crédito de imagem da Fig. 3f e uma referência (van den Brink, Pfeffer e Donner, 2019), corrigidos no PDF e no HTML. Li isso por um resumo automático da página, não pelo texto. Nada indica mudança em números; os números do Shine continuam "não lidos na íntegra".
- **Coronel-Oliveros 2021, "nova versão".** O Crossref registra uma "new version" do [artigo](https://doi.org/10.1371/journal.pcbi.1008737) datada de 2021-03-02, duas semanas após a publicação; o registro não diz o que mudou. Li o texto da versão do PubMed Central (apenas trechos: introdução, partes do modelo e discussão). Ficou confirmado: conectoma de 90 regiões (atlas AAL); os parâmetros α, β e r0 são estáticos (neuromodulação tônica); os próprios autores propõem, como trabalho futuro, mapas de receptores para a expressão heterogênea, que é o que o executor fará com o atlas de Hansen 2022. Atualização 31/12: os valores numéricos (Jansen-Rit original: A 3,25; B 22; a 100; b 50; C 135 etc.) foram lidos no texto e conferem com o executor.
- **Não resolvido nesta rodada:** PET por sexo e fase do ciclo (duas buscas no PubMed devolveram só trabalhos sem relação), texto completo do Du 2023 e traçador de PET de ocitocina (não repetidos), fonte primária do Neuralink. Seguem abertos.

## Rodada 8 (2026-12-30): pedidos do Claude Code ao executor v0

Origem: `docs/handoff/001-analise.md` e `status.md`. Nenhum DOI desta rodada foi conferido no Crossref; vêm dos registros do OpenAlex. Nível de leitura de cada item entre parênteses.

### Nicotina e acetilcolina: o que sustenta cada direção
- [Coronel-Oliveros 2022/23, NeuroImage 265:119782](https://doi.org/10.1016/j.neuroimage.2022.119782) (publicado online em dez/2022, volume de jan/2023). Li o texto da versão 4 do preprint por um resumo automático da página, não o texto publicado; pode haver diferenças.
- Dados: 18 fumantes saudáveis destros, estudo duplo-cego cruzado, goma com 4 mg de nicotina contra placebo, em repouso e numa tarefa Go/No-Go.
- Modelo: a nicotina **reduz** o acoplamento global α e, junto com ele, a constante de inibição de retorno C4 = (0,3 + 0,6α)C. Valores ajustados: α = 1,315 (placebo, repouso), 1,290 (nicotina, repouso), 1,240 (nicotina, tarefa). Varreduras: α de 0,8 a 1,5 e β de 0 a 0,06.
- **Atenção à escala:** essas faixas não são as do artigo de 2021 (α de 0 a 1, β de 0 a 0,5). Os dois cenários não podem compartilhar valores.
- Direção: o modelo de 2021 tem mais acetilcolina → mais inibição local → integração. O de 2022/23 tem nicotina → menos acoplamento e menos inibição → segregação. Os autores dizem que a diferença para um modelo anterior (que usava ganho maior e acoplamento menor) é usar inibição de retorno reduzida. Eles também afirmam que a nicotina não é um fármaco pró-colinérgico completo, como os inibidores de colinesterase. Portanto as duas direções não são contradição direta, e sim dois cenários com fármacos e parametrizações diferentes.
- **Mapa α4β2:** mapa de PET em 100 regiões Schaefer. Correlação negativa modesta com a mudança na força nodal, só na tarefa (p = 0,0471; o valor de r não veio no que li). Acrescentar o mapa ao modelo **não melhorou o ajuste** (p = 0,4291 contra substitutos uniformes e 0,2367 contra aleatórios). Consequência: a pista de nicotina com k = -0,1 não tem apoio do próprio artigo; k continua hipótese.
- Limites declarados pelos autores: o modelo é complexo demais para provar causa; conectoma e mapas de PET não são individuais e vêm de populações diferentes; amostra pequena; fumantes podem ter mais receptores nicotínicos que os não fumantes dos mapas.

### De densidade de receptor a parâmetro: o que se faz na literatura
Não achei fórmula publicada que converta densidade de receptor em parâmetro por princípios; a prática é escala linear com parâmetros livres ajustados a dados. Todos só resumo, salvo indicação.
- [Deco 2018](https://doi.org/10.1016/j.cub.2018.07.083): mapa de 5-HT2A modula o ganho num modelo de campo médio, ajustado a dados de LSD (texto completo lido no PDF em 31/12: Eq. 12, g = 1 + sE × densidade de 5-HT2A, só no ganho da população excitatória; sE = 0 é o placebo; ótimo perto de 0,2; 90 regiões AAL; mapa embaralhado ajusta pior, p < 0,0016).
- [Gendra 2024](http://hdl.handle.net/10230/69601) (tese, só resumo): a densidade de 5-HT2A controla o ganho sináptico médio das conexões excitatórias para pirâmides da camada 5, num modelo laminar.
- [Monge-Asensio 2026](https://doi.org/10.3389/fncom.2026.1854866) (texto completo, trechos; 24 participantes, atomoxetina 40 mg contra placebo, fMRI de repouso): receptores adrenérgicos e dopaminérgicos, atomoxetina; os parâmetros por receptor isolados não diferiram entre condições, mas a organização coletiva convergiu para as afinidades de ligação.
- [Zhou e Funck 2026](https://doi.org/10.5281/zenodo.22968444) (biblioteca de software, licença Apache-2.0): expressões simbólicas como a + b × receptor, com a e b livres, ajustados a fMRI. É a mesma forma da nossa regra base × (1 + k × z).
- [Bossard 2026](https://doi.org/10.48550/arxiv.2608.00306) (preprint, só resumo): modelos receptor-cientes servem para perguntas mecanísticas selecionadas, mas o ajuste macroscópico não identifica uma causa molecular única.
- [Siebenhühner 2024](https://doi.org/10.1016/j.isci.2024.111111) (preprint, texto completo): a densidade de receptores covaria com a centralidade das redes de sincronia de fase em MEG de repouso: positivamente em delta, teta e gama (e em alfa baixo para GABA-A e NMDA) e negativamente em alfa alto e beta, com GABA, NMDA, dopamina, muscarínico e a maioria da serotonina; 5-HT1b, mu-opioide, H3, CB1 e α4β2 mostram covariância negativa de delta a beta. Serve para validar direção, não para fixar parâmetros.
- Conclusão: k deve ser um intervalo explorado, marcado como hipótese. Nada achado que converta diferença de sexo ou idade em parâmetro.

### Artigo de 2026 sobre gêmeos biofísicos (idade e sexo)
[Herzog 2026, Nature Biomedical Engineering](https://doi.org/10.1038/s41551-026-01823-3) (só resumo; acesso fechado): fMRI de repouso de 6.986 pessoas em 16 países (controles, comprometimento cognitivo leve, Alzheimer, demência frontotemporal). Modelos individuais ajustaram melhor que modelos de grupo, reproduziram o acoplamento entre excitabilidade regional e volume cerebral e "captaram idade, sexo e neurodegeneração". Isso é excitabilidade **ajustada**, não densidade de receptor convertida. O resumo diz que código e mais de 3 milhões de simulações foram liberados; onde estão não verifiquei.

### Mapa Schaefer: origem e termos
- A parcelação vem de [Schaefer 2018](https://doi.org/10.1093/cercor/bhx179), distribuída no repositório CBIG do grupo Yeo (GitHub). A licença desse repositório não pude confirmar (a página não abriu). **Artigo lido em texto real (Edge, 31/12/2026, texto completo da página da OUP):** o método (gwMRF) foi aplicado a 1489 jovens de 18 a 35 anos do GSP e o artigo publica parcelações de **400, 600, 800 e 1000** parcelas; a versão de **100 parcelas** que usamos **não está no texto que li** (o artigo aponta o repositório; o número 100 vem do repositório/Hansen, não verificado aqui). Os autores agrupam as parcelas em 7 e 17 redes como em Yeo 2011.
- Repositório do Hansen (`netneurolab/hansen_receptors`): licença CC BY-NC-SA 4.0, segundo o README (leitura por resumo automático, cópia de 22/11/2026). A pasta `data/schaefer` tem redes estruturais e funcionais médias do grupo para o atlas Schaefer; a fonte dos dados e o número de regiões **não** constam no que li. Mapas de PET: citar os artigos originais (tabela S3 do repositório). Dados de MEG: seguem os termos de acesso aberto do HCP.
- Pendente: confirmar a origem do conectoma (provavelmente HCP, não verificado) no artigo do Hansen 2022 ou nos arquivos do repositório antes de publicar derivados.

### Ponto de trabalho do cérebro típico (resposta à pergunta (a))
Não achei um número publicado de sincronia de fase em repouso que sirva de alvo. Achei critérios:
- [Siebenhühner 2025](https://doi.org/10.1101/2025.08.18.670813) (preprint, texto lido por trechos): modelo de osciladores com atrasos pequenos ajustado a MEG de repouso; o melhor encaixe foi num regime **metaestável**, com atrasos pequenos, tempos de vida realistas e conectividade funcional de força intermediária e alta variabilidade.
- [Williams 2023](https://doi.org/10.1016/j.neuroimage.2023.120318) (só resumo): modelo ajustado à sincronia de fase alfa (8 a 12 Hz) em MEG de repouso (N = 75, validação em N = 30); o modelo com atrasos dependentes da distância foi o mais provável.
- Leitura minha, não achado: o índice de integração de 0,99 é o oposto de "intermediário e variável". O ponto típico deveria ser definido por dois critérios: sincronia intermediária e variável no tempo, e pico espectral na faixa alfa. O modelo v0 não tem atrasos de condução; os dois estudos sugerem testá-los.

### Rodada 8, adendo: modelo multifrequência com plasticidade inibitória (2026)
[Coronel-Oliveros 2026, PLoS Comput Biol 22:e1013463](https://doi.org/10.1371/journal.pcbi.1013463) (texto aberto, lido por trechos: introdução, tabela de parâmetros, resultados de ρ, K e sono, limitações; o texto veio do PubMed Central).
- **Problema que ele trata:** a saturação da sigmoide por hiperexcitabilidade em modelos de massa neural de cérebro inteiro. A solução é uma plasticidade sináptica inibitória (ISP): uma equação a mais ajusta a inibição de retorno C4 para manter a taxa de disparo das células piramidais perto de um alvo ρ, com constante de tempo τ. Isso pode estar ligado ao nosso ponto saturado (integração 0,99), mas são coisas diferentes (saturação da sigmoide e sincronia); é uma hipótese a testar, não um fato.
- **ρ não é frequência.** É o alvo de taxa de disparo e desloca o ponto de equilíbrio excitação/inibição: ρ baixo dá oscilações delta-teta, intermediário dá alfa e alto dá beta-gama (figura 4D, com K = 0,5).
- **Duas subpopulações por região** (alfa e gama), com proporção rα. Tabela: A^α 3,9; B^α 26,4; a^α 120; b^α 60; ξmax 5; r 0,56; limiar 6 mV; C 135. **São valores diferentes dos do artigo de 2021** (A 3,25; B 22; a 100; b 50): outra parametrização.
- **Ajuste a dados:** EEG reconstruído na fonte de participantes saudáveis (45, segundo um resumo automático do texto), conectoma AAL de 90 regiões. Grades de 41 valores: K de 0 a 1, ρ de 1 a 4 Hz, τ de 0,01 a 50 s (escala logarítmica). Ajuste de sono: vigília K = 1,44 e ρ = 2,56 Hz; N3 K = 0,52 e ρ = 2,1 Hz (média de 50 sementes). Os tamanhos de amostra de fMRI do sono não batem no artigo (71 no texto de resultados; 63 incluídos e 15 analisados nos métodos).
- **Limitações dos autores, que coincidem com o nosso plano:** a excitabilidade é modulada de forma homogênea; eles propõem modular por região a partir de mapas de receptores e de expressão gênica. Efeitos de fármacos ainda não foram validados experimentalmente, e os sinais simulados são menos regulares que um alfa clássico.
- **Código:** segundo o artigo, GitHub `carlosmig/EEG-Dementias` (pasta "JR ReDLat + Sleep"), espelhado no Zenodo (10.5281/zenodo.18841259). Não consegui abrir o repositório (limite do serviço de leitura) nem o Zenodo (bloqueado aqui); a licença do código não consta no texto que li. Verificar a licença antes de qualquer uso.
- Primeiro artigo do mecanismo ISP, só pela lista de referências, não lido: [Homeodynamic feedback inhibition control in whole-brain simulations](https://doi.org/10.1371/journal.pcbi.1012595).

### Rodada 9 (2026-12-30): dois experimentos no modelo v0
Não são achados de literatura: são simulações do nosso modelo, ainda não mescladas na ramificação principal (ramificações `exp/isp` e `exp/delays`).
- **Atrasos de condução:** abaixo de cerca de 7 ms (uniforme) nada muda; de 8 ms o pico vai para ~8 Hz, mas a integração cai para o piso do acaso. A troca é brusca.
- **Plasticidade inibitória (ISP):** remove o colapso em alfa alto, mas o pico continua em ~5 Hz e o ponto saturado (α 0,5) segue em 0,99. Precisa de centenas de segundos para assentar.
- Até aqui um pico na faixa alfa só apareceu junto com baixa sincronia. Combinar as duas coisas é hipótese a testar, não resultado.
- Fontes dos atrasos lidas só por trechos (Williams 2023; Siebenhühner 2025). Detalhes: `docs/handoff/004-result.md`, `005-result.md`, `006-answer-to-code.md`.

**Correção (2026-12-30, revisão do Claude Code):** onde a Rodada 9 diz "piso do acaso", o certo é que uma integração de cerca de 0,03 fica **abaixo** do nível do acaso (as fases tendem a se cancelar). O piso para N fases independentes é cerca de 0,886/√N: 0,089 com 100 regiões e 0,073 com 148. A medida de Kuramoto só enxerga fases iguais, então não distingue fases que se cancelam de fases sem relação.
**Dado empírico novo:** [Williams 2023](https://doi.org/10.1016/j.neuroimage.2023.120318) (texto aberto, lido por trechos) reporta, em MEG de fonte, alfa 8 a 12 Hz, 75 pessoas, olhos abertos e 148 regiões, parâmetro de ordem de Kuramoto com média 0,05 e desvio 0,03, e wPLI mediano de 0,09 entre pares. Não é meta nem validação: o número de regiões, o filtro e a reconstrução de fontes diferem dos nossos. Detalhes em `docs/handoff/007-answer.md`.

**Adendo (Rodada 9): o que o Williams 2023 diz sobre atrasos.** [Williams 2023](https://doi.org/10.1016/j.neuroimage.2023.120318), texto aberto lido até a Seção 3.7 e a Discussão (figuras suplementares e números da Fig. 6 não vistos). O artigo compara três modelos de atraso (isócrono, misto, por distância) com oscilador Wilson-Cowan, pico de 12,9 Hz nos valores médios dos priors (dado: 9,83 Hz). wPLI mediano dos modelos ajustados: 0,35, 0,27 e 0,17, contra 0,09 medido; Kuramoto 0,05 a 0,06 contra 0,05. O modelo por distância ganhou da versão com atrasos embaralhados (Seção 3.7). Não encontrei: correlação entre rede simulada e medida, nem queda do travamento com a distância. Prior de velocidade 8 ± 2 m/s e de atraso 10 ± 3 ms (priors, não resultados). Detalhes em `docs/handoff/008-answer.md`.

## Rodada 10 (2026-12-30): conferências do ISP e inventário de cenários

Origem: `docs/handoff/015-answer.md` e `016-answer.md`. Nível de leitura entre parênteses.

**Resumo:** (1) o modo "full" do nosso `zeta_pyr` é o do artigo ISP de 2026, que **não tem atrasos**; (2) C4 é absoluto e o artigo **não dá C4min**; (3) ρ = 3,25 a 3,75 fica fora da faixa do artigo (2,0 a 3,0); (4) nenhum artigo liga GABA/glutamato medidos por MRS aos parâmetros B/A do Jansen-Rit; (5) o 5-HT2A em Deco 2018 modula só o ganho excitatório; (6) só envelhecimento e síndrome de Down têm direção clara na frequência do pico alfa.

### Modelo ISP (texto completo lido)
- [Coronel-Oliveros 2026](https://doi.org/10.1371/journal.pcbi.1013463) (texto completo; figuras, suplemento e lista de referências não vistos; equações vêm de conversão de texto): ζ_pyr = S(x1 − x2) e o termo de longo alcance entra na equação de x1, então "full" bate com o artigo. A regra de C4 é τ·dC4/dt = ζ_inh (ζ_pyr − ρ)(C4/C − C4min/C)^β, com β = 1; C4 inicial = 0,25 C; **sem valor de C4min** no texto nem na Tabela 2 (o 3,375 é hipótese). Tabela 2: ρ = 2,5 (faixa 2,0 a 3,0). Ajustes: vigília ρ = 2,56 e K = 1,44; N3 ρ = 2,1 e K = 0,52 (conectoma de jovens, 90 × 90 AAL, 31 homens, não o de 82 regiões do ReDLat; sem atrasos; r_alfa = 0,5; com K = 0,5 e r_alfa = 0,5, ρ baixo dá delta-teta, intermediário dá alfa e alto dá beta-gama). Em N3 o EEG simulado mostra oscilações lentas de grande amplitude.
- [Stasinski 2024](https://doi.org/10.1371/journal.pcbi.1012595) (trechos): outra regra (wFIC multiplica y2 dentro da sigmoide), com atrasos (comprimento do trato / 5 m/s), ajustada a fMRI. É um precedente de JR + plasticidade inibitória + atrasos no TVB.
- **Hipótese nossa:** sob ISP, C4 é uma variável de estado; "reduzir C4 em x %" não é perturbação válida. Acetilcolina e nicotina ficam com k = 0.

### Ligação de neuroquímica a parâmetros (016)
- Nenhum artigo de massa neural Jansen-Rit achado que converta GABA ou glutamato (MRS) em B ou A. Existem estudos de fármacos em modelos DCM, com direção mas sem tamanho transferível: [Moran 2011](https://doi.org/10.1371/journal.pone.0022790) (isoflurano em ratos; EPSP glutamatérgico cai linearmente, IPSP GABAérgico sobe e satura; resumo), [Adams 2020](https://doi.org/10.1523/jneurosci.1689-19.2019) (tiagabina; preprint bioRxiv 2019, trechos: 20 adultos de 67,5 ± 4,2 anos, tiagabina 10 mg, aumento da inibição GABAérgica tônica em piramidais profundas e interneurônios; probabilidades posteriores, sem tamanho transferível), [Shaw 2020](https://doi.org/10.1016/j.neuroimage.2020.117189) (cetamina; resumo e trechos). Os 20 % do executor seguem como hipótese sem fonte para o tamanho.
- [Deco 2018](https://doi.org/10.1016/j.cub.2018.07.083) (texto completo, PDF do manuscrito aceito): o mapa de 5-HT2A multiplica **só** o ganho excitatório, g0 = 1 + sE × densidade, com sE ≈ 0,2 (ajuste a LSD; Eq. 12 do artigo, sE positivo no ótimo). Modelo de campo médio, não Jansen-Rit. Mapa embaralhado ajusta pior.

### Regiões (016)
- [Thomson 2024](https://doi.org/10.1016/j.neubiorev.2024.105728) (texto completo): GABA mais baixo no grupo límbico, em crianças; no cingulado anterior g = −0,4 (p < 0,05, não sobrevive ao limiar rigoroso); glutamato e Glx sem efeito significativo em nenhuma região.
- [Du 2023](https://doi.org/10.1038/s41380-023-02079-y) (**só resumo**; texto não acessível): NAA e GABA menores no córtex frontal, glutamato maior no pré-frontal.
- [Davis 2025](https://doi.org/10.1016/j.bpsc.2024.11.014) (texto completo): ROIs do atlas AAL (CPF dorsolateral e ventromedial, orbitofrontal, amígdala, ínsula, cingulado anterior); resultado de mGlu5 é **um valor médio** (18,43 % acima dos controles, d = 0,84; 15,21 % acima da depressão); 18 por grupo, 13 mulheres e 5 homens em cada.

### Direção esperada no EEG (016)
- Envelhecimento: pico alfa mais lento ([Merkin 2021, preprint](https://www.biorxiv.org/content/10.1101/2021.08.31.458328v1.full-text): 85 jovens e 92 idosos; após correção aperiódica o pico segue mais lento e a potência de pico deixa de diferir).
- Autismo: [Neo 2023](https://doi.org/10.1038/s41398-023-02681-2) (resumo e métodos lidos): alfa relativo menor (g = −0,35), gama maior (absoluto 0,37, relativo 1,06), delta, teta e beta semelhantes; idade, sexo e QI não moderaram; **não analisou frequência de pico**.
- Bipolar: [Su 2024](https://doi.org/10.3389/fnins.2024.1424666) (resumo e trechos): potência geralmente aumentada em delta, teta, beta e gama; alfa heterogêneo.
- Síndrome de Down: [Hamburg 2021](https://doi.org/10.1186/s11689-021-09392-z) (resumo): espectro mais lento, menos alfa e beta, maior variância da frequência do pico (adultos, 25 contra 25).
- Borderline: ver Deiber 2023 e Chmiel 2025 acima; alfa relativo menor e delta maior.
- Consequência para o executor: autismo, bipolar e borderline só podem falhar numa checagem se o executor medir **potência relativa por banda**.

### O que ainda precisa de leitura ou de pessoa
- Du 2023 é de acesso fechado e sem cópia aberta (conferido no OpenAlex): fica **só no nível de resumo**; para região e idade use o Thomson 2024 (aberto, lido por inteiro). Davis 2025: valores por região (não vêm no artigo); Moran, Adams, Shaw, Su, Hamburg em texto completo.

## Rodada 11 (2026-12-30): direção do EEG por idade, sono e nicotina

Origem: `docs/handoff/019-answer.md`. Nível de leitura em cada item; quase tudo só resumo ou trechos.

**Resumo:** (1) o artigo ISP de 2026 só diz, numa frase sobre figura, que o N3 simulado tem oscilações lentas de grande amplitude, e reporta conectividade **menor** no N3, não sincronia de fase; (2) infância: pico alfa mais lento e mais delta/teta relativo; (3) bipolar: a maioria dos estudos mede potência **absoluta**, então não há direção para fatias relativas; (4) não achei números de fatias de banda para adultos saudáveis; (5) nicotina: menos delta e teta, mais beta e pico alfa **mais rápido**.

- **Sono N3 (ISP 2026, texto completo):** o texto não traz número de amplitude; fala de "oscilações lentas de alta amplitude" (Fig. 9D, figura não vista). Conectividade fMRI e de envelope do EEG caem no N3 (K = 0,52 contra 1,44 em vigília). Não há medida de sincronia de fase. Nosso modelo, com ρ baixo, **trava** a rede (R de 0,93 a 0,98): é o oposto do que o artigo ajusta. Hipótese, marcar como limite.
- **Sono N3 em gente:** ondas de 0,5 a 2 Hz, pico a pico acima de 75 µV, em frontal, em pelo menos 20 % de uma época de 30 s ([Ishii 2024](https://doi.org/10.3389/frsle.2024.1322995), resumo e trechos). O limite em µV não vale para o modelo.
- **Infância e adolescência:** o pico alfa sobe com a idade e a densidade relativa migra para frequências mais altas, com queda geral de potência, sobretudo delta e teta ([Miskovic 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4554821), resumo); depois de separar o sinal aperiódico, sobe a frequência de pico, não a potência ([Cellier 2021](https://doi.org/10.1016/j.dcn.2021.100969), 96 pessoas de 3 a 24 anos, resumo); em MEG de 9 a 17 anos, nos meninos delta e teta caem e beta e gama sobem ([Cerebral Cortex 2022](https://doi.org/10.1093/cercor/bhac023), resumo).
- **Bipolar ([Su 2024](https://doi.org/10.3389/fnins.2024.1424666), tabela 4 lida):** 10 estudos, qualidade média 5,6 de 9; potência na maioria **absoluta**; alfa cai em 4, sobe em 4 e não muda em 2. Sem direção clara para fatias relativas.
- **Adultos saudáveis em repouso:** achei só mapas normativos em nível de fonte, sem números ([Scientific Reports 2023](https://doi.org/10.1038/s41598-023-39700-7), 17 pessoas, olhos fechados, bandas 1-4, 4-8, 8-13, 13-30, 30-47,5 Hz). Não há fonte com tabela para dizer quanto 95 % de alfa se afasta de pessoas reais.
- **Nicotina aguda:** menos delta e teta, mais beta e frequência alfa dominante mais alta ([PMC2788071](https://pmc.ncbi.nlm.nih.gov/articles/PMC2788071), resumo); estudos de privação divergem sobre quais bandas mudam ([Foulds 2015](https://pubmed.ncbi.nlm.nih.gov/25491928/)). O cenário do modelo baixa o pico alfa, o contrário. Acetilcolina: não pesquisada.

**Rodada 11, complemento (acetilcolina):** escopolamina (bloqueio muscarínico) aumenta delta e teta e reduz alfa e beta ([Sci Rep 2017](https://doi.org/10.1038/s41598-017-06165-4), resumo/introdução). Donepezila em adultos mais velhos saudáveis reduziu alfa e beta e, num segundo experimento, aumentou delta ([PMC3169575](https://pmc.ncbi.nlm.nih.gov/articles/PMC3169575), resumo). Direção: menos acetilcolina = espectro mais lento; mais acetilcolina = sem direção clara. Fatias de banda de adultos saudáveis: ainda sem fonte com tabela; conjunto aberto LEMON ([Babayan 2019](https://doi.org/10.1038/sdata.2018.308)) permite calcular.

## Rodada 12 (2026-12-31): auditoria de leitura em texto real

**Por que:** o Vinicios não confia em resumos automáticos de páginas. Oito agentes releram as fontes do caderno em texto real (PMC em texto completo, arquivos de repositório, páginas abertas; um deles também pelo Edge), cada um numa faixa de linhas, e compararam o que o caderno diz com o que o texto diz. Relatórios em `docs/handoff/drafts/audit-A` a `audit-H`. Nenhum número novo foi inventado; onde só havia resumo, está marcado. Não é aconselhamento médico nem jurídico.

**O que se sustenta:** todos os números conferidos de Willett, Card, Wairagkar, Hansen (1.238 pessoas, 19 mapas), Salsano, Roalf (d = −0,82), Tan, Chakravarty e das fontes abertas de livro-texto; os parâmetros do Coronel-Oliveros 2021 batem com o executor (A 3,25; B 22; a 100; b 50; C 135 etc.); a licença do Hansen é CC BY-NC-SA 4.0 sem cláusulas extras (similaridade 0,9931 com o texto SPDX; comparação com o site da CC segue impossível, acesso 403); nenhuma retratação entre 34 registros; a correção do Shine 2021 (DOI 10.1038/s41593-021-00891-9) trata só de crédito de imagem e de uma referência que faltava.

**Correções (o que o caderno dizia → o que o texto diz):**
1. **Smart 2019 (mGlu5):** o "17% maior em homens" é a média simples de 9 regiões (pré-frontal, estriado, ínsula, hipocampo, amígdala), sem occipital, temporal nem parietal; a amígdala sozinha não foi significativa (p = 0,062); a massa de traçador injetada foi maior nas mulheres (p = 0,045); 25 homens e 49 mulheres. É potencial de ligação, não densidade de receptor; a fórmula e o raciocínio "mais receptores / afinidade / ocupação" são nossos. O artigo tem texto completo no PMC (antes marcado "só resumo").
2. **Glutamato no autismo:** não há "direção que diverge". Thomson 2024 (meta-análise, texto completo): GABA e NAA menores, sem diferença geral de Glu/Glx. Du 2023 (acesso fechado, só resumo): Glu maior no córtex pré-frontal e Glx menor na substância branca. Saleh 2024: temporal direito GABA +9,8% e Glu −7,9% (56 autistas, 30 controles, 7 a 18 anos); à esquerda sem diferença.
3. **Dois "Thomson 2024" diferentes** (MRS no desenvolvimento, Cerebral Cortex; meta-análise de MRS em autismo): rotular 2024a e 2024b. No de Cerebral Cortex, a ligação com a memória é pequena (r = 0,27, só GABA+) e "uma região" não é limite declarado pelos autores. Porges 2021 (GABA frontal sobe na infância) e Thomson 2024 (GABA parietal cai de 5 a 35 anos) têm regiões, métricas e idades diferentes: não são uma curva só.
4. **Síndrome de Down:** Hamburg 2021 não acha pico alfa diferente (occipital 10,32 contra 10,27 Hz, p = 0,224); diferem a variância do pico e a potência (mais delta e teta, menos alfa e beta). O item (6) do resumo da Rodada 10 ("só envelhecimento e Down têm direção clara no pico alfa") exagera para Down. Direção de EEG para Down vem de Geiger 2024 e Goeldner 2022 (ausência ou redução do pico alfa, teta proeminente perto de 4 Hz, espectro mais lento; Goeldner foi em adolescentes).
5. **Bipolar, dopamina (Ashok):** Chang (DAT maior) estudou pacientes eutímicos, não deprimidos; Anand (DAT menor) usou grupo misto; D2/3 elevado aparece sobretudo na mania psicótica. **Tseng:** p da razão Glx/GABA é 0,023 (o 0,002 é só do Glx). A metanálise de MRS de 2026 acha Glx e Gln elevados, sem diferença em Glu nem GABA.
6. **McKeon 2024:** é estudo medido (7 T MRS + EEG, N = 164, 10 a 32 anos), não "só hipótese" (só resumo lido). **Dubol:** 2020, não 2021.
7. **Coronel-Oliveros 2021:** α e β (ganhos excitatório e inibitório) são acréscimos do artigo ao Jansen-Rit, ligados à acetilcolina; "o mais usado" não está no texto; o artigo não tem atrasos de condução nem velocidade (o 8 m/s e os atrasos são nossos); a matriz do artigo é AAL-90, a nossa é Schaefer-100 só cortical. A frase "valores numéricos não lidos" está desatualizada: lidos, batem com `typical.json`. Há sinal de "nova versão" (2 mar 2021) no mesmo DOI; texto lido é o do PMC.
8. **Coronel-Oliveros 2022/23 (nicotina):** "o mapa α4β2 não melhora o ajuste" vale para o preprint v4 (23/10/2022; p = 0,4291 e 0,2367). O v3 (22/04/2022) dizia o contrário na tarefa (p = 0,0472 e 0,0238). Citar a versão; o texto publicado no NeuroImage não foi lido (ScienceDirect bloqueou).
9. **Coronel-Oliveros 2026 (sono):** K é parâmetro ajustado de acoplamento global, não conectividade medida (a conectividade funcional empírica e simulada cai no N3 em frase separada). Grade 41 × 41 com K de 0 a 3 e ρ de 2 a 3 Hz; as varreduras 1D usam ρ de 1 a 4 Hz e τ de 0,01 a 50 s. Os 45 controles saudáveis do ReDLat (71,2 ± 7,2 anos; 29 mulheres) forneceram tanto a conectividade estrutural quanto o EEG de repouso usado no ajuste. C4,min não tem valor no artigo (o 3,375 é hipótese nossa). Parcelamento AAL90 com 82 áreas (inclui hipocampo e amígdala). Código e dados: o artigo declara GitHub (carlosmig/EEG-Dementias) e Zenodo (10.5281/zenodo.18841259); abertura dos links não testada.
10. **Artigo homeodinâmico (PMC11637364):** descreve o mecanismo relacionado dFIC no Jansen-Rit, não é "o primeiro artigo do ISP"; o artigo de 2026 não o cita no texto lido.
11. **Siebenhühner 2024:** a covariância positiva com a força dos nós de sincronia é em delta a alfa e gama (GABA_A e NMDA); em alfa alto e beta é zero ou negativa; texto completo do preprint lido.
12. **Nicotina (Rodada 11):** o resultado do estudo é só alfa dominante mais alto; menos delta e teta e mais beta vêm da introdução do artigo. **Neo 2023:** o gama relativo vem de só 2 estudos. **Davis 2025:** o grupo borderline tinha depressão maior comórbida. **Ishii 2024** é revisão; o critério citado vem do manual AASM. **Chmiel:** o termo é "hiperarousal". **Goeldner:** EEG só em adolescentes. **Kubota 2025:** faltava DOI. **Zorrilla 2018** é revisão e o DOI não resolve (checar por título no PubMed). **Livezey** é de 2021 na versão impressa. **Hansen 2022:** o atlas inclui dados subcorticais; só as análises dos autores são corticais. **Oganesian:** o limite "rede inteira" não é redação do artigo. **LeDoux:** o link PMC3600914 é "Evolution of human emotion: a view through fear" (Prog Brain Res), não o artigo da Neuron.
13. **OpenStax:** a tabela vem do capítulo sobre o circuito de Papez e inclui hipocampo e estriado; o 10 a 15% de micróglia vem só da página da Oregon (MSU e Oregon são o mesmo capítulo).
14. **Parâmetros do executor que são escolhas nossas, não do artigo (hipótese):** `nicotine-2023` (α 0,4), `acetylcholine-2021` (α 0,6; β 0,3; dentro das faixas do artigo), `isp_params` (ρ 3,5; τ 0,5, diferentes dos padrões do artigo, 2,5 e 2 s).
15. **Licença/dados:** o comentário de `cortex.py` (linha 24) chama o OpenNeuroDerivatives de CC0, mas no ds000114-fmriprep o campo License está vazio; só o ds000114 de origem é CC0. Faltam nos créditos do site: agradecimento e citações do HCP, Gorgolewski 2013, Esteban 2019, Fischl 1999 e TemplateFlow, e o link CC BY-NC-SA ao lado do Hansen. O repositório ainda não tem arquivo LICENSE. A conta do Kuramoto (0,886/√N) e o 0,05 ± 0,03 de Williams 2023 não foram conferidos no texto.
16. **Lista de Fontes:** 49 dos 82 DOIs do corpo não aparecem nela; Simmonite 2023, Patkee 2021 e Teng 2025 estão sem link; Dalla Porta 2026 sem título nem DOI; a linha da Rodada 3 diz "leitura integral" de Smart e a lista diz "só resumo" (agora texto completo).

**Lidos em texto real em 31/12 (PDF ou Edge), saem desta lista:** Gao 2017, Deco 2018, Williams 2023, Jabès 2021, Siebenhühner 2024, Østergaard 2024, Monge-Asensio 2026, Chmiel 2025, Giannoulis 2025 (ver audit-J). Vários PDFs são preprints, não a versão final.

**Lidos por trechos em 31/12 (rodada 032; resumo, métodos e as seções onde cada afirmação foi conferida, sem leitura página por página):** Livezey 2020 (arXiv v1), Guetschel 2024 (31 no resumo, 34 no corpo), Pun 2024 (preprint bioRxiv), Lavazza 2025, Okorokova 2018 (modelo avaliado contra o simulador TouchSim, não em pessoas), Flesher 2021 (preprint bioRxiv, 2019), Thomson 2024 (preprint medRxiv), Davis 2025, Le 2026, Oganesian 2024 e Merk 2022 (manuscritos aceitos do PMC).

**Ainda só em resumo ou não lido (mantêm a marca):** Du 2023, Zhang, Kaasinen, Jovanovic, Zubieta, Le 2026 (texto real: Edge e PDF; a seção de bipolar foi lida: 77 pessoas com bipolar entre 2.298, evidência sobretudo de uma coorte com cetamina; faltam as tabelas suplementares por estudo), Sublette, Herzog 2026 (fechado), Jansen-Rit 1995 (fechado), Gendra 2024 (só resumo; o PDF está atrás de verificação anti-robô), Schaefer 2018 (lido em texto real, ver acima) e as duas páginas do Purves (NBK10795: o livro só pode ser consultado pela busca, por acordo com a editora; não contornei).

**Pedido 023 (fontes e propagação):** ver `docs/handoff/023-answer.md`.
