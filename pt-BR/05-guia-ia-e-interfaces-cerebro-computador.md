# Guia 5: IA e interfaces cérebro-computador (eixo do TCC)

## Como ler este guia

Os Guias 1 a 4 explicaram o cérebro e as medidas. Este guia trata do outro lado do seu TCC: como a IA lê esses sinais e o que já foi demonstrado em pessoas. Ele segue o mesmo formato: fatos com fonte e nível de leitura, **Analogia (não é da fonte)**, **O que não dá para dizer** e **Teste a si mesmo**.

Três avisos antes de começar:

- Os passos 1 a 4 vêm do caderno de pesquisa, sem artigos novos, então não têm mais certeza que o caderno. O passo 5 (próteses) vem de duas buscas novas no OpenAlex; Hargrove 2017 foi lido em texto; Flesher 2021 e Okorokova 2018 foram lidos por trechos (em 31/12), e os outros dois só por resumo ou metadados. Os três estudos de fala (Willett, Card, Wairagkar) foram lidos em texto aberto por trechos, e o caderno pede que os números sejam conferidos no texto antes de entrarem no TCC.
- Livezey 2020, Guetschel 2024, Pun 2024 e Lavazza 2025 foram lidos por trechos em 31/12 nos PDFs da pasta (resumo, métodos e as seções em que conferi cada afirmação; não li página por página); Livezey (arXiv v1, maio de 2020) e Pun (preprint do bioRxiv, março de 2024) são versões anteriores às da revista, e a versão citada vem marcada em cada linha.
- Sobre o Neuralink, o caderno **não tem artigo primário revisado por pares**. O que há é imprensa e informação da empresa, e este guia separa as duas coisas.

As definições de EEG, PET e MRS estão no Guia 3.

## 1. O que é uma interface cérebro-computador e o que a IA faz nela

Uma interface cérebro-computador (BCI, do inglês) lê sinal do cérebro, traduz esse sinal e o usa para controlar algo: um cursor, uma prótese, um texto, uma voz. A cadeia, em passos:

1. **Sinal:** o que o sensor registra. Nos sistemas mais avançados do caderno, são disparos de neurônios do córtex motor, lidos por matrizes de microeletrodos dentro do córtex. Nos de EEG, é a atividade somada na superfície (Guia 3, passo 2).
2. **Características:** números extraídos do sinal, como a taxa de disparo de cada eletrodo ou a potência numa faixa de frequência.
3. **Decodificador:** o modelo de aprendizado de máquina que mapeia as características para uma saída (uma palavra, um movimento).
4. **Saída e retorno:** o texto, a voz ou o movimento aparecem, e a pessoa vê ou ouve o resultado, o que lhe permite ajustar o que tenta fazer.

O caderno resume o ponto central: nos sistemas mais avançados hoje, o sinal é atividade de disparo no córtex motor e a IA traduz esse padrão para linguagem ou movimento, de um participante por estudo, e **nenhum decodifica sentimento**. O que se decodifica é intenção de movimento ou de fala.

A ELA, mencionada nos estudos, é uma doença que degenera os neurônios que comandam os músculos (essa definição é conhecimento meu e não está no caderno): a pessoa pode pensar a fala, mas não a produz com clareza, e a BCI pega o sinal antes do músculo.

**Analogia (não é da fonte):** é como um intérprete que ouve só o murmúrio da plateia (o sinal) e tenta dizer o que a plateia quer pedir. Quanto mais próximo do falante, melhor ele entende. A analogia falha porque o intérprete aprende a língua de uma vez, e o decodificador precisa ser recalibrado quando o sinal muda (passo 2).

**O que não dá para dizer:** que a IA “lê a mente”. Nos estudos do caderno ela traduz a atividade motora de uma pessoa, treinada com os dados dessa pessoa, para uma saída de linguagem ou movimento.

**Teste a si mesmo:** que parte da cadeia você trocaria para passar de um sistema invasivo para um de EEG, e o que você espera que aconteça com a qualidade do sinal?

## 2. Decodificadores: de sinal a comando

O que a literatura do caderno diz sobre o modelo que fica no meio da cadeia:

| Fonte | Tipo e leitura | O que diz |
| --- | --- | --- |
| [Livezey 2020](https://doi.org/10.1093/bib/bbaa355) | Revisão; lido por trechos na versão arXiv v1 (maio de 2020), anterior à da revista | Cobre redes feedforward, convolucionais (CNN) e recorrentes (LSTM, GRU); entradas desde disparos neurais até fMRI; diz que aprendizado profundo tem superado com frequência métodos lineares, mas não dá números, e que em fMRI e fNIRS há exemplos em que não superou. Desafios declarados: pouca quantidade de dados (com poucos dados, atributos feitos à mão podem vencer), interpretabilidade, mudança do sinal entre dias (por exemplo, pequeno deslocamento do eletrodo) e tempo de cálculo em tempo real (um decodificador LSTM+CNN citado decodificava a cada 100 ms, e um mais simples abaixo de 25 ms) |
| [Guetschel 2024](https://doi.org/10.1088/1741-2552/ad8962) | Revisão; lido por trechos (PDF da pasta, sem checar se é a versão final da revista) | 81 artigos sobre aprendizado de representação profunda em EEG; a maioria usa transfer learning; não há benchmark padrão nem modelo de fundação adotado pela comunidade. O resumo diz 31 artigos com autoencoders e o corpo do texto diz 34 (conferido nos dois lugares), então o número deve ser usado com cautela |
| [Pun 2024](https://doi.org/10.1038/s42003-024-06784-4) | Preprint do bioRxiv (março de 2024), lido por trechos | O desempenho de BCI intracortical se degrada quando a relação entre intenção e atividade neural muda em relação ao treino do decodificador. O estudo propõe uma medida de instabilidade feita só com o sinal neural, sem rótulos de intenção, e a testa com dois participantes do BrainGate2 (142 e 28 dias, decodificadores fixos): correlação de Pearson 0,93 e 0,72 com o desempenho do cursor. Serve para decidir quando recalibrar, e não propõe um decodificador mais robusto; n = 2 |
| [Merk 2022](https://doi.org/10.1016/j.expneurol.2022.113993) | Revisão (manuscrito aceito do PMC, lido por trechos em 31/12; tema conferido: extração de características, modelos, validação cruzada e generalização) | Aprendizado de máquina para decodificar estados cerebrais em estimulação profunda adaptativa: extração de características, modelos comuns e boas práticas de treino e teste para que o resultado generalize em clínica |

A lição em comum é que o decodificador não é o problema sozinho: o **sinal muda** (eletrodo desloca, a relação entre intenção e atividade muda), e por isso Livezey e Pun apontam a mesma fragilidade.

Um termo novo: *transfer learning* (que o caderno não define; definição minha) é reaproveitar um modelo treinado em dados de várias pessoas ou tarefas para partir de uma base melhor numa pessoa nova, que tem poucos dados.

**Analogia (não é da fonte):** um decodificador é como uma tradutora que aprendeu o sotaque de uma pessoa numa semana de conversa e, num dia em que o falante está rouco, erra mais. A analogia falha porque o sotaque do cérebro muda por razões físicas (o eletrodo) e por mudanças de como a pessoa tenta falar.

**O que não dá para dizer:** que um tipo de rede é “o melhor”. Livezey diz que o profundo tem superado o linear, sem números, e Guetschel diz que não há benchmark padrão para comparar.

**Teste a si mesmo:** por que a falta de benchmark padrão em EEG torna difícil comparar dois decodificadores publicados?

## 3. Fala e comunicação: o que foi demonstrado em pessoas

Três estudos do caderno, lidos em texto aberto por trechos (resumo, participante, resultados principais e limitações). Os números vêm da leitura por trechos e precisam ser conferidos no texto antes de entrarem no TCC.

| Estudo | O que foi feito | Resultado principal | Limite declarado |
| --- | --- | --- | --- |
| [Willett 2023](https://doi.org/10.1038/s41586-023-06377-x) | Quatro matrizes de microeletrodos (duas na área 6v, o córtex pré-motor ventral, e duas na área 44, parte da área de Broca) em uma pessoa com ELA que não fala de forma inteligível; os disparos neurais da fala tentada viram texto | Taxa de erro de palavras de 9,1% com vocabulário de 50 palavras e 23,8% com 125 mil; 62 palavras por minuto, 3,4 vezes o recorde anterior (a fala natural é de cerca de 160) | Um participante; vocabulário grande ainda com erro de quase um quarto das palavras |
| [Card 2024](https://doi.org/10.1056/NEJMoa2314132) | 256 eletrodos intracorticais no giro pré-central esquerdo de um homem de 45 anos com ELA; texto lido em voz sintetizada parecida com a voz anterior à doença | 99,6% de acurácia (50 palavras) no primeiro dia, após 30 minutos de dados; 90,2% com 125 mil palavras no segundo dia; 97,5% em conversas livres por mais de 248 horas ao longo de 8,4 meses | Um participante; estudo de caso |
| [Wairagkar 2025](https://doi.org/10.1038/s41586-025-09127-3) | 256 microeletrodos no giro pré-central ventral; a voz é sintetizada de forma instantânea, com retorno de áudio em circuito fechado, e o participante modula entonação e canta melodias curtas | Ouvintes leigos transcreveram a voz sintetizada com taxa de erro de palavras mediana de 43,75%, contra 96,43% da fala disartírica residual do participante | Um participante com ELA que ainda vocalizava de forma limitada |

**Taxa de erro de palavras** é a fração de palavras decodificadas erradas; 9,1% quer dizer que, em média, cerca de uma palavra em onze sai errada (conta minha, a partir do número do caderno).

O caderno liga o desempenho a dois fatos neurais que o Willett relata: a sintonia para os articuladores da fala (língua, lábios, mandíbula) está **misturada no espaço**, de modo que uma região pequena do córtex basta, e a representação detalhada dos fonemas **persiste anos após a paralisia**.

O caderno cita ainda uma revisão de neuropsiquiatria: [Oganesian 2024](https://doi.org/10.1038/s44222-024-00177-2), que trata de decodificar o estado dos sintomas e usá-lo como retorno para ajustar, em circuito fechado, a estimulação cerebral profunda, e aponta como limite que muitos dispositivos não registram a rede inteira. Essa revisão (Nature Reviews Bioengineering, manuscrito aceito do PMC) foi lida por trechos em 31/12: o tema e o limite da rede inteira conferem (há uma seção sobre os biomarcadores serem distribuídos em redes e sobre dispositivos que não gravam em rede); não traz dados novos.

**Analogia (não é da fonte):** é como instalar um microfone dentro de uma sala onde a pessoa ainda tenta falar baixinho: o sistema não precisa que a boca funcione, só que o plano de fala ainda exista no córtex. A analogia falha porque o sistema não ouve “o pensamento”, e sim a tentativa motora de falar.

**O que não dá para dizer:** que esses sistemas funcionam em qualquer pessoa. Os três estudos têm um participante cada, e os resultados são de condições de laboratório descritas nos artigos.

**Teste a si mesmo:** por que 97,5% de acurácia em um participante, em conversas livres, não permite prever a acurácia em outra pessoa com outra doença?

## 4. Neuralink: o que a empresa informou e o que ainda não é literatura revisada

O caderno **não tem artigo primário revisado por pares** com os resultados dos ensaios da Neuralink. A busca no OpenAlex achou comentários, visões gerais e ética ([Lavazza 2025](https://doi.org/10.3389/fhumd.2025.1553905), análise conceitual, lida por trechos: nota que atualizações importantes eram comunicadas por redes sociais e que o primeiro ensaio só foi registrado no ClinicalTrials.gov em 21/05/2024; [Drew 2024](https://doi.org/10.1038/d41586-024-00304-4), notícia da Nature), e não um relatório primário. Isso é um limite da minha busca, e não prova de que não exista publicação.

O que existe, em imprensa e comunicados, e que deve ser tratado como **informação da empresa ou relato de imprensa**:

- A Reuters relatou que a Neuralink tinha 21 participantes inscritos em testes no mundo, contra 12 em setembro, e que o implante vem sendo testado em pessoas com lesão medular, que o usam para cursor, jogos e navegação ([Reuters via Yahoo](https://www.yahoo.com/news/articles/elon-musks-neuralink-says-21-183038116.html)).
- A empresa diz que alguns participantes passaram de 10 bits por segundo, contra 8 a 10 bits por segundo de um mouse em pessoas sem limitação motora, e que abriu um ensaio de fala chamado VOICE ([resumo na imprensa](https://mezha.ua/en/news/neuralink-telepathy-2-years-of-tests-308110/)).
- Depois das primeiras cirurgias houve mudanças no implante e no procedimento para reduzir a perda de sinal por deslocamento dos fios-eletrodo (mesmo resumo); a imprensa médica descreve que a equipe compensou parte disso alterando os algoritmos de processamento de sinal ([MDLinx](https://www.mdlinx.com/article/new-neuro-tech-lets-patients-type-talk-and-game-with-only-their-thoughts-early-trial-results-and/2EXSH3FUkrYWGBa5e9vspP)).
- No Reino Unido, sete pacientes foram operados entre outubro e dezembro de 2025 no estudo GB-PRIME, para avaliar segurança e funcionamento ([UCLH](https://www.uclh.nhs.uk/news/seven-gb-prime-patients-now-participating-neuralink-trial)).

Os links de imprensa vieram do caderno e não foram reabertos agora; trate os números como relatos. **Bits por segundo** é uma medida de taxa de informação, e comparar com as palavras por minuto dos estudos de fala exige converter as duas para a mesma unidade, o que o caderno ainda não fez.

O terceiro item é o que mais importa para o TCC. A conexão é minha, e não das fontes: o deslocamento do eletrodo é do mesmo tipo de problema que Livezey 2020 lista como mudança do sinal entre dias, e a Pun 2024 descreve para a relação entre intenção e atividade (passo 2).

**Analogia (não é da fonte):** é como comparar duas montadoras, uma que mostra no artigo cada medição do carro e outra que só dá comunicados. Os comunicados podem ser verdadeiros, mas o leitor não consegue conferir como foram medidos. A analogia falha porque um comunicado também pode ser exato, e a falta de artigo é uma limitação de quem confere.

**O que não dá para dizer:** que o Neuralink “faz” algo melhor ou pior que os sistemas acadêmicos. Não há, no caderno, métricas da empresa na mesma unidade dos artigos.

**Teste a si mesmo:** que três coisas você pediria num artigo da Neuralink para poder compará-lo ao Card 2024?

## 5. Ligação com o simulador e limites para o TCC

**O que o caderno já tem sobre a ligação.** O executor (simulador) vai do degrau dos receptores para um sinal comparável ao do EEG. Um decodificador de IA faz o caminho inverso: lê o sinal e estima o que o circuito está fazendo. Como um decodificador precisa de dados com verdade conhecida para ser testado, e dados humanos invasivos são raros e caros, o caderno levanta a hipótese de usar sinais sintéticos do simulador com parâmetros controlados (por exemplo, mais ou menos inibição) para ver se o decodificador recupera o parâmetro e quanto ruído tolera. O caderno chama isso de **hipótese de trabalho, não um resultado**.

O que precisaria ser verificado antes de usar a ideia: se os sinais sintéticos de um modelo de massa neural são realistas o bastante para esse teste. Isso depende de resolver as lacunas dos Guias 3 e 4: a relação entre inclinação aperiódica e equilíbrio de excitação e inibição é contestada, e os parâmetros por condição têm incerteza. **Atualização de 30/12/2026 (Guia 7):** o sinal do simulador hoje tem cerca de 95 % da potência em alfa no repouso experimental, não tem o fundo 1/f do EEG real e, no sono profundo, trava a rede de um jeito que o artigo de referência não mostra. Ou seja, é mais limpo que um sinal real, e um decodificador que funciona nele **não** está validado para pessoas.

**O que o caderno ainda não cobre (lacunas para o TCC):**

1. **Próteses.** Você citou próteses no TCC, e os estudos do caderno são de fala e comunicação. O caderno não tinha estudo de prótese de braço ou de movimento quando este guia foi escrito; fiz uma primeira busca (os estudos entraram também na seção de atualização do Guia 6) (OpenAlex, 2012 em diante), com um estudo lido e outro só identificado. [Flesher 2021](https://doi.org/10.1126/science.abd0380) (Science; li por trechos no PubMed Central e, em 31/12, o preprint do bioRxiv de maio de 2019, também por trechos; a mediana de 20,9 s para 10,2 s e os arranjos de 88 canais conferem no preprint, e a versão da Science não foi comparada linha a linha): um participante, homem de 28 anos com lesão medular cervical; dois arranjos de 88 canais cada (176 no total) no córtex motor decodificam a intenção de movimento e dois arranjos de 32 canais cada (64 no total) no córtex somatossensorial (área 1) evocam sensação de toque por microestimulação. Com a estimulação, o tempo mediano das tentativas bem-sucedidas num teste clínico de braço caiu de 20,9 s para 10,2 s, e a maior parte do ganho veio da fase de agarrar. Limites declarados pelos autores: estudo de um participante, o participante via a mão robótica em todas as tentativas (então o resultado não isola o toque da visão) e só um esquema de estimulação foi testado. [Bouton 2016](https://doi.org/10.1038/nature17435) (Nature) aparece na busca como estudo de controle cortical de movimento em tetraplegia, mas só vi título e palavras-chave, sem resumo, então não descrevo resultados. Para amputados (membro ausente, com sinal tirado dos músculos ou nervos do coto, e não do córtex), uma segunda busca achou, lidos só pelo resumo: [Hargrove 2017](https://doi.org/10.1038/s41598-017-14386-w), um ensaio randomizado cruzado com 8 amputados transumerais que tinham feito uma cirurgia de transferência de nervos (reinervação muscular dirigida), em que o reconhecimento de padrões de EMG (sinal elétrico do músculo) superou o controle direto em dois testes funcionais (SHAP p = 0,041; teste dos prendedores p = 0,024, 90,2 ± 39,6 s contra 137 ± 60,2 s) e 7 dos 8 preferiram o primeiro; ensaio domiciliar de 6 a 8 semanas, texto completo conferido no PDF; e [Savitz 2025](https://doi.org/10.1097/sap.0000000000004273), uma revisão que descreve que reconhecimento de padrões e aprendizado de máquina podem vir a substituir a dependência de amplificar cirurgicamente o sinal. Aqui a IA lê EMG do coto, o que é diferente da BCI no córtex dos passos 1 a 3. [Okorokova 2018](https://doi.org/10.1088/1741-2552/aae398) (lido por trechos em 31/12) propõe um modelo simples para devolver toque por estimulação do nervo; ele foi ajustado e avaliado contra respostas simuladas pelo TouchSim (um simulador das fibras do tato, baseado em dados de macacos), e não testado em pessoas.
2. **Neuralink primário.** Procurar publicação em revista ou documento técnico da empresa e comparar métricas na mesma unidade.
3. **Números dos três estudos de fala** conferidos contra o texto.
4. **Leitura em profundidade** de Livezey, Guetschel e Pun: feita em 31/12 por trechos (ver a tabela do passo 2); falta a leitura página por página.
5. **Distinção entre decodificar intenção e decodificar estado** (por exemplo, o foco de Oganesian 2024 em sintomas): o caderno só mostra a primeira com dados em pessoas.

Três regras de decisão minhas para o TCC, para você aceitar ou mudar:

1. Cada número de desempenho entra com o estudo, o número de participantes e a unidade.
2. Informação da empresa fica marcada como tal, separada de artigo revisado.
3. O texto diz o que o sistema decodifica (intenção motora ou de fala) e nunca sugere que ele decodifica sentimento.

**Analogia (não é da fonte):** testar um decodificador com sinais do simulador é como testar um corretor ortográfico com textos nos quais você plantou os erros: você sabe a resposta certa. A analogia falha porque os erros plantados podem ser mais fáceis que os reais, e o mesmo vale para sinais sintéticos mais limpos que os de uma pessoa.

**O que não dá para dizer:** que um decodificador que funciona em sinal sintético funcionará em pessoas.

**Teste a si mesmo:** o que a hipótese de usar sinais sintéticos testa bem, e o que ela não consegue testar?

## Teste de compreensão e gabarito

- Gabarito dos passos 1 e 2
  - **Passo 1:** de invasivo para EEG, o que muda é o sinal: em vez de disparos de neurônios dentro do córtex, o sensor registra atividade somada na superfície (Guia 3, passo 2). Esperar sinal menos detalhado é uma inferência minha, que o caderno não mede.
  - **Passo 2:** sem benchmark padrão, dois decodificadores são testados em dados e tarefas diferentes, e a diferença de resultado pode vir dos dados, e não do modelo (Guetschel 2024).
- Gabarito dos passos 3 a 5
  - **Passo 3:** cada estudo tem um participante, com uma doença e um local de implante específicos, e o próprio caderno marca isso como limite.
  - **Passo 4:** exemplos de pedido: número de participantes e tarefa, taxa de erro de palavras na mesma unidade do Card 2024, e como o desempenho foi medido ao longo do tempo (o caderno registra que o Card relatou 8,4 meses).
  - **Passo 5:** testa bem se o decodificador recupera um parâmetro que você controla e quanto ruído tolera; não testa se os sinais sintéticos se parecem com os de uma pessoa, o que é uma lacuna aberta.

## Fontes e limites

Os trabalhos dos passos 1 a 4 vêm do caderno de pesquisa; Flesher, Bouton, Hargrove, Savitz e Okorokova (passo 5) vêm de buscas novas e ainda não estão no caderno. Conferi no Crossref 10 DOIs dos passos 1 a 4: todos resolvem para o trabalho citado, sem retratação registrada. O ano do Livezey segue o registro (2020, publicação online); o caderno o chama de 2021, ano do número da revista.

- Fala: [Willett 2023](https://doi.org/10.1038/s41586-023-06377-x), [Card 2024](https://doi.org/10.1056/NEJMoa2314132), [Wairagkar 2025](https://doi.org/10.1038/s41586-025-09127-3) (texto aberto, lido por trechos; números a conferir no texto).
- Decodificadores: [Livezey 2020](https://doi.org/10.1093/bib/bbaa355) (arXiv v1, por trechos), [Guetschel 2024](https://doi.org/10.1088/1741-2552/ad8962) (por trechos), [Pun 2024](https://doi.org/10.1038/s42003-024-06784-4) (preprint, por trechos), [Merk 2022](https://doi.org/10.1016/j.expneurol.2022.113993) (manuscrito aceito, por trechos), [Oganesian 2024](https://doi.org/10.1038/s44222-024-00177-2) (manuscrito aceito, por trechos).
- Neuralink: [Lavazza 2025](https://doi.org/10.3389/fhumd.2025.1553905) (por trechos), [Drew 2024](https://doi.org/10.1038/d41586-024-00304-4) (notícia); imprensa e comunicados citados no passo 4.

Limites: este guia não reavalia os níveis de leitura do caderno. Próteses têm uma fonte lida em texto (Hargrove 2017), duas por trechos (Flesher 2021 em preprint, Okorokova 2018) e duas só por resumo ou metadados (Bouton 2016, Savitz 2025), todas na lacuna 1 do passo 5. Conferi no Crossref os DOIs de Flesher, Bouton, Hargrove, Savitz e Okorokova: todos resolvem para o trabalho citado, sem retratação registrada. As analogias são minhas; não as cite. Eu não sou um leitor leigo: marque onde travar.

## Conexões com os outros guias

- **Vem de:** Guia 3 (o que é EEG e o que ele não diz) e Guia 7 (o simulador e seus limites atuais).
- **Para o TCC:** use as três regras de decisão do passo 5 e, junto, os limites do Guia 7, seção 4, quando falar de sinais sintéticos.
