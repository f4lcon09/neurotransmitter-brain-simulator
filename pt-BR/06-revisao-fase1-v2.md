# Fase 1: literatura para o simulador de neurotransmissores (rodada 2)

O simulador tem base normativa e modelos publicados para se apoiar, mas o dado por condição é esparso e o principal proxy de validação por EEG está contestado. A arquitetura precisa de dois níveis: um núcleo de pesquisa com incerteza explícita e uma camada didática simples por cima.

## Arquitetura sugerida pelo objetivo didático

O núcleo de pesquisa usa um modelo de massa neural por região, com densidades de receptor do atlas como parâmetros regionais e incerteza em cada valor. A camada didática não reescreve a ciência: mostra o mesmo núcleo com poucos controles (excitação, inibição, três a quatro neuromoduladores) e saídas visuais simples, e declara o grau de evidência de cada parâmetro. Há uma plataforma aberta em autismo que se descreve como gerador de hipóteses in silico ([Neuron ASD 2026](https://doi.org/10.1007/s12021-026-09839-5), não lido na íntegra; o conteúdo exato ainda precisa ser conferido, e este não é o artigo de referências de EEG que eu havia anotado como Alvarado 2026).

## Base normativa

O atlas de [Hansen 2022](https://doi.org/10.1038/s41593-022-01186-3) reúne PET de 1.238 saudáveis em 19 receptores e transportadores, parcelados em 100 regiões corticais e normalizados por z-score, e mostra que as densidades predizem a potência MEG por banda. Limites declarados pelos autores: PET sem resolução laminar, só córtex nas análises, e sem separar idade e sexo, que ficam como trabalho futuro. Isso fixa o que o executor pode afirmar: padrão relativo entre regiões, não concentração absoluta.

## Modelos de massa neural e neuromodulação

[Coronel-Oliveros 2021](https://doi.org/10.1371/journal.pcbi.1008737) usa Jansen-Rit em 90 regiões com três parâmetros de neuromodulação (ganho excitatório α, ganho inibitório β, inclinação do filtro r0), e mostra que o ganho inibitório muda integração e segregação com transições críticas. É um molde direto para o controle didático: dois botões, um resultado visível. [Shine 2021](https://doi.org/10.1038/s41593-021-00824-6) (não lido na íntegra) dá o mapeamento teórico de neuromodulação para parâmetros de sistema. [Dalla Porta 2026](https://doi.org/10.1073/pnas.2532072123) (preprint lido por trechos; usa mapas de expressão gênica do Allen Human Brain Atlas para CHRM1 e CHRM2, não PET, em 68 regiões; a heterogeneidade só sincroniza mais com adaptação alta; o texto final do PNAS pode ter outro título) usa mapas de receptor muscarínico em 68 regiões.

Para estados de sono e vigília, a literatura recente é majoritariamente em camundongo: [Teng 2025](https://doi.org/10.1073/pnas.2514202122) (não lido na íntegra) descreve liberação rítmica e sincronizada de neuromoduladores no sono NREM. Não encontrei mapa de receptor humano por estado; estados entram como modulação de parâmetros, não como dado.

## Validação por EEG: o ponto frágil

[Gao 2017](https://doi.org/10.1016/j.neuroimage.2017.06.078) (preprint lido por trechos) propôs a inclinação aperiódica como índice de E/I. [Chakravarty 2025](https://doi.org/10.1038/s42003-025-09315-x) testou isso em redes simuladas (STN-GPe e cortical simplificada) e concluiu que a inclinação não é preditor confiável de E/I em termos de parâmetros de rede ou condutância. [Martínez-Cañada 2023](https://doi.org/10.1002/dad2.12477) mostra a alternativa: calibrar um modelo de rede recorrente de 5.000 neurônios LIF contra inclinações observadas, o que vira uma inferência dependente do modelo, não uma medida direta; os próprios autores listam como limite a ausência de acoplamento entre regiões.

Dois confundidores práticos para a Fase 3: a inclinação muda com o estado de vigilância em humanos e camundongos ([Østergaard 2024](https://doi.org/10.1371/journal.pone.0301406), texto completo; nos humanos são estados de vigília do EEG), e muda com fármacos ([Salvatore 2024](https://doi.org/10.1152/jn.00445.2023), não lido na íntegra). Do lado químico, a MRS mede concentração estática de GABA e glutamato, não a dinâmica sináptica; tratar GABA como "inibição" e Glx como "excitação" é convenção, e a literatura que sustenta essa ressalva ainda precisa ser localizada (a referência que eu tinha anotado para isso não conferiu).

## Condições

**Autismo.** [Thomson 2024](https://doi.org/10.1016/j.neubiorev.2024.105728) reporta GABA e NAA menores, mais marcados em crianças e em regiões límbicas, com variação por fatores demográficos e metodológicos. [Du 2023](https://doi.org/10.1038/s41380-023-02079-y) (não lido na íntegra) reporta GABA frontal menor e glutamato pré-frontal maior, com idade como confundidor. A direção do glutamato diverge entre as duas. Para EEG, a literatura de inclinação aperiódica em autismo é mista ([Matyjek 2026](https://doi.org/10.1002/aur.70314), não lido na íntegra, descreve resultados mistos e efeito da tarefa).

**Bipolaridade.** [Zhang 2026](https://doi.org/10.1016/j.ajp.2026.105238) (não lido na íntegra): 61 estudos, Glx e Gln elevados (ACC, occipital), sem diferença em Glu ou GABA, medicação não separada. [Simmonite 2023](https://doi.org/10.1016/j.biopsych.2022.08.004) (não lido na íntegra): GABA rostral maior, só seis estudos. A revisão de EEG aperiódico transdiagnóstico ([Le 2026](https://doi.org/10.1111/pcn.70143), lido por trechos; 77 pessoas com bipolar entre 2.298) diz que a evidência em bipolar é limitada demais para síntese quantitativa.

**Borderline.** Sem assinatura consolidada. [Sublette 2026](https://doi.org/10.1016/j.jpsychires.2026.05.028) (não lido na íntegra): 5-HT1A alto atribuível ao humor, não ao borderline (21 com borderline). [Davis 2025](https://doi.org/10.1016/j.bpsc.2024.11.014) (manuscrito aceito, lido por trechos): mGlu5 frontolímbico maior com 18 pacientes (VT, não BPND), preliminar. [Gradinger 2019](https://doi.org/10.1097/j.pain.0000000000001641) (não lido na íntegra): sem diferença em Glu/GABA na ínsula posterior. Parâmetros com intervalo largo.

**Síndrome de Down.** Aqui há um conflito que o simulador deve expor. Em camundongos, uma hipótese proposta é o excesso de inibição GABAérgica ([Zorrilla de San Martín 2018](https://doi.org/10.1016/j.freeradbiomed.2017.10.002), não lido na íntegra), e um ensaio fase II com modulador negativo GABA-A α5 testou isso em humanos ([Goeldner 2022](https://doi.org/10.1186/s11689-022-09418-0), texto aberto, lido por trechos). No EEG humano de crianças pequenas, [Geiger 2024](https://doi.org/10.1016/j.nbd.2024.106643) acha inclinação aperiódica menor (29 com Down), o que, se a inclinação indexasse E/I, apontaria excitação relativa maior, o oposto do modelo animal; os autores dizem que o papel da inclinação como medida de E/I não está firmado. Em MRS humana, o glutamato-glutamina do hipocampo não difere entre 46 adultos com Down e 39 controles ([Tan 2014](https://doi.org/10.1186/1866-1955-6-42)), e o ensaio fase II com o modulador GABA-A α5 não superou o placebo no desfecho principal ([Goeldner 2022](https://doi.org/10.1186/s11689-022-09418-0)); há também mio-inositol elevado desde o cérebro em desenvolvimento ([Patkee 2021](https://doi.org/10.1016/j.nbd.2021.105316), não lido na íntegra). Para o executor: Down entra com duas hipóteses concorrentes marcadas, não com um valor único.

## Sexo e fases da vida

PET em saudáveis mostra diferenças de sexo em vários sistemas, mas com amostras pequenas e resultados nem sempre concordantes: D2-like extraestriatal maior em mulheres ([Kaasinen 2001](https://doi.org/10.1176/appi.ajp.158.2.308), não lido na íntegra), diferenças em 5-HT1A e SERT ([Jovanovic 2008](https://doi.org/10.1016/j.neuroimage.2007.10.016), não lido na íntegra) e em ligação ao receptor mu-opioide com idade e sexo ([Zubieta 1999](https://doi.org/10.1176/ajp.156.6.842), não lido na íntegra), mGlu5 ([Smart 2019](https://doi.org/10.1007/s00259-018-4252-4), não lido na íntegra). Um estudo anterior relatou ausência de diferença de sexo em 5-HT1A (Stein 2008, citado de memória; link ainda não localizado). [Zsido 2017](https://doi.org/10.1080/09540261.2017.1397607) (não lido na íntegra) cobre flutuação hormonal na vida feminina. Não achei meta-análise cruzando sexo e receptor. Isso favorece tratar sexo como modulador com incerteza, não como par de perfis fixos.

## Trajetória etária

Serotonina cai com a idade em adultos: efeito grande em 5-HT2A, moderado em transportador, pequeno em 5-HT1A, com possível viés de publicação ([Karrer 2019](https://doi.org/10.1016/j.neurobiolaging.2019.03.021)). Para GABA por MRS, a trajetória assimétrica (subida inicial, platô, queda gradual) vem de [Porges 2021](https://doi.org/10.7554/eLife.62575) (preprint lido por trechos; voxel frontal quando disponível, só 3 conjuntos com idosos). Glutamato é menor em idosos ([Roalf 2020](https://doi.org/10.1016/j.neurobiolaging.2020.07.015), não lido na íntegra). Na infância, Glx e GABA+ caem de forma acentuada ([Thomson 2024](https://doi.org/10.1093/cercor/bhae046), lido por trechos). Atenção: parte da queda de GABA em idosos é efeito de composição de tecido, e o resultado depende da correção aplicada ([Maes 2018](https://doi.org/10.1002/hbm.24201), não lido na íntegra).

## Lacunas

Down em PET ou MRS humana robusta; sexo por fase da vida; mapas de receptor por estado mental. O atlas é normativo adulto saudável.

Coverage: Hansen, Chakravarty, Coronel-Oliveros, Thomson (autismo), Martínez-Cañada, Geiger, Karrer, Smart, Porges, Roalf, Salsano, Tan, Goeldner, Davis, Deiber, Chmiel, Giannoulis e Sano tiveram o texto integral aberto via PubMed Central, mas li o resumo e trechos (amostra, métodos principais e limites), não cada seção; Hansen, Chakravarty, Coronel-Oliveros, Thomson, Martínez-Cañada, Geiger e Karrer foram lidos com mais profundidade na rodada anterior; os demais vieram como resumo ou registro. O texto integral de Sublette 2026 não estava disponível. A correção publicada de Shine 2021 e a nova versão de Coronel-Oliveros 2021 não foram abertas. Busquei PubMed, Consensus, OpenAlex e web; Embase e outras bases não foram varridas. A revisão anterior dizia que as buscas de sexo e ciclo de vida voltaram vazias; isso estava errado, uma delas devolveu dois artigos que eu não abri, e esta rodada refez a busca.

## Atualização de 30/12/2026: Rodadas 4 a 6 e guias de aprofundamento

Esta seção acrescenta o que mudou depois do texto acima; o texto acima não foi reescrito, então onde houver diferença vale esta seção.

**Autismo.** [Kubota 2025](https://doi.org/10.1038/s41380-025-03440-z) (texto aberto, lido por trechos): 7 T, 33 adultos com autismo e 52 controles; glutamina maior no tálamo (p = 0,008) e na junção têmporo-parietal direita (p = 0,006), sem efeito de diagnóstico na razão Glu/GABA; os autores falam, de forma presumida, em ciclo glutamina-glutamato aumentado.

**Síndrome de Down.** Não achei PET ou MRS de GABA em humanos com Down (limite da minha busca). [Lin 2016](https://doi.org/10.1016/j.nicl.2016.06.001): NAA e Glx menores só com demência, mioinositol maior em todos (22 com Down, 15 controles). [Goeldner 2022](https://doi.org/10.1186/s11689-022-09418-0): o alvo foi atingido no EEG, mas o desfecho principal foi parecido entre placebo (29%), dose baixa (20%) e dose alta (25%). O nível de leitura de Lin, Dekker e Belbin não está registrado.

**Bipolaridade.** [Ashok 2017](https://doi.org/10.1038/mp.2017.16) (texto aberto, lido por trechos): evidência dopaminérgica mista, sem valor único de D2 utilizável. [Sano 2024](https://doi.org/10.1038/s41398-024-03107-3): PDE10A estriatal menor no bipolar I (25 contra 27), sem separar por humor. Correção ao parágrafo acima: [Le 2026](https://doi.org/10.1111/pcn.70143) é um trabalho de EEG, e não de MRS; o achado de Glx e glutamina elevados é de Zhang 2026 (61 estudos, lido só pelo resumo), e não de Le.

**Borderline.** [Deiber 2023](https://doi.org/10.1007/s10548-023-01005-3): EEG de alta densidade, 16 contra 16, alfa relativa menor e delta maior em eletrodos parietais (exploratório), pacientes quase todas mulheres. [Chmiel 2025](https://doi.org/10.3390/ijms26178230) e [Giannoulis 2025](https://doi.org/10.3390/biomedicines13071783): revisões heterogêneas, com hiperconectividade do pré-cúneo como padrão mais estável.

**Sexo e idade.** [Smart 2019](https://doi.org/10.1007/s00259-018-4252-4) (só resumo): [11C]ABP688, 74 voluntários saudáveis (25 homens, 49 mulheres, idade média 20); ligação (BPND) 17% maior em homens, sem relação com fase menstrual. Esse número é de ligação do traçador e não equivale a 17% mais receptores. [Thomson 2024](https://doi.org/10.1093/cercor/bhae046) (trechos): um voxel parietal posterior, 86 pessoas (31 crianças, 22 adolescentes, 33 adultos), GABA+ e Glx caem muito na infância e depois ficam estáveis.

**Interfaces e IA (eixo do TCC), ver Guia 5.** Fala: Willett 2023, Card 2024 e Wairagkar 2025 (um participante cada; números a conferir no texto). Decodificadores: Livezey 2020 (arXiv v1; no registro; o caderno diz 2021), Guetschel 2024 e Pun 2024 (preprint) lidos por trechos em 31/12 nos PDFs da pasta. Neuralink: sem publicação primária revisada achada. Próteses: [Flesher 2021](https://doi.org/10.1126/science.abd0380) lido em texto (um participante, ARAT, 20,9 s para 10,2 s com estimulação do córtex somatossensorial); Hargrove 2017 em texto completo, Okorokova 2018 por trechos; Savitz 2025 só por resumo.

**Guias** (documentos separados, com analogias marcadas como minhas): Guia 1, do neurônio ao sentimento; Guia 2, neurotransmissores, hormônios e receptores; Guia 3, como medir o cérebro; Guia 4, as quatro condições; Guia 5, IA e interfaces.

**Lacunas atuais.** Texto integral de Du 2023, Sublette 2026, Tseng 2024, Livezey e Guetschel; página de livro-texto aberto para mGlu5, MRS e faixas de Hz de alfa, teta e delta; traçador de PET para receptor de oxitocina; publicação primária da Neuralink; busca ampliada de próteses, inclusive de amputados; PET por sexo e fase do ciclo; correção de Shine 2021 e nova versão de Coronel-Oliveros 2021.

## Atualização de 30/12/2026 (noite): Rodadas 7 a 11 e o mapa dos guias

Esta seção acrescenta o que mudou depois da seção anterior; o texto acima não foi reescrito.

**O que entrou nas Rodadas 7 a 11 (resumo; detalhes e níveis de leitura no caderno):**
- **7:** correção do Shine 2021 e "nova versão" do Coronel-Oliveros 2021 conferidas só por resumo; os valores numéricos dos parâmetros do artigo de 2021 **não** foram lidos.
- **8:** pedidos do Claude Code. Nicotina e acetilcolina nos modelos; do receptor ao parâmetro (não há fórmula publicada); licença do mapa Schaefer e do Hansen; ponto de trabalho do cérebro típico; modelo ISP de 2026 (lido por trechos).
- **9:** dois experimentos no modelo (atrasos e ISP) e o dado empírico de sincronia do Williams 2023 (Kuramoto 0,05 ± 0,03).
- **10:** ISP lido por inteiro; ligação de neuroquímica a parâmetros (nenhum artigo converte MRS em parâmetro); regiões (Thomson 2024, Davis 2025); direção esperada do EEG por condição.
- **11:** EEG por idade, sono profundo (N3), bipolar em potência absoluta, nicotina e acetilcolina.

**Lacunas atuais (substituem a lista anterior onde divergirem):** fatias de banda de adultos saudáveis (proposta: calcular no conjunto aberto LEMON); Du 2023, que é de acesso fechado e fica só no resumo; Sublette 2026 e Tseng 2024, só resumo; publicação primária da Neuralink; PET por sexo e fase do ciclo; traçador de PET de oxitocina; figuras do artigo ISP de 2026 (não vistas).

**Mapa dos guias (ordem de estudo sugerida):**
1. [Guia 1](01-guia-neuronio-ao-sentimento.md): do neurônio ao sentimento (base de tudo).
2. [Guia 2](02-guia-neurotransmissores-hormonios-receptores.md): neurotransmissores, hormônios, receptores; ocitocina, medo, mGlu5, acetilcolina e nicotina.
3. [Guia 3](03-guia-como-medir-o-cerebro.md): como cada medida é feita (EEG, PET, MRS, E/I, Kuramoto).
4. [Guia 4](04-guia-condicoes-e-nivel-de-evidencia.md): as quatro condições e o nível de evidência.
5. [Guia 7](07-guia-o-modelo-e-seus-limites.md): o simulador, o que mostrou e onde erra (depende dos Guias 1 a 4).
6. [Guia 5](05-guia-ia-e-interfaces-cerebro-computador.md): IA e interfaces para o TCC (usa o Guia 7).
7. Este Guia 6, como mapa e resumo; depois, o [caderno](00-caderno-de-pesquisa.md), que é a fonte de tudo.

## Atualização (31/12/2026): auditoria de leitura em texto real
Oito agentes releram as fontes do caderno em texto real, não em resumos automáticos. O que se sustenta: os números conferidos dos artigos de BCI, do Hansen, dos meta-análises de MRS e dos parâmetros do Coronel-Oliveros 2021. O que mudou está na **Rodada 12** do caderno (16 itens), com destaque para: o “17% de mGlu5” é a média de 9 regiões; o glutamato no autismo não “diverge”; o pico alfa em Down **não** difere (Hamburg 2021); atrasos e velocidade do simulador são nossos, não do artigo; K é parâmetro ajustado; e faltam créditos e licença no site. Mapa de estudo: leia primeiro o Guia 7 (atualizado), depois o Guia 4 (atualizado) e o Guia 2 (Smart).

