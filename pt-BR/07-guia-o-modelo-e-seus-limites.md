# Guia 7: o modelo (simulador), o que ele já mostrou e onde ele ainda erra

30 de dez. de 2026 · @Vinicios

**Aviso.** Este projeto é pesquisa e portfólio. Não faz diagnóstico nem dá orientação médica. Tudo o que está aqui descreve o **nosso modelo**, e não cérebros de pessoas reais, até haver dados reais (Fase 3).

## Como ler este guia

Este guia liga os outros seis: usa o vocabulário dos Guias 1 e 2 (neurotransmissor, receptor), as medidas do Guia 3 (EEG, PET, E/I) e os achados do Guia 4 (condições). O código vive em outro lugar (`brain_executor/`, escrito pelo Claude Code); aqui explico só o que importa para entender e discutir o simulador. Os números vêm do caderno (Rodadas 7 a 11) e dos relatórios `docs/handoff/` (015 a 021). **Nada aqui é resultado em pessoas.** Analogias estão marcadas como minhas.

## 1. O que é uma "massa neural" e por que o simulador usa uma

Simular cada neurônio do cérebro é inviável. Um **modelo de massa neural** descreve, em vez disso, grupos de neurônios por poucas equações (um grupo excitatório, um inibitório, o que um manda para o outro). O modelo de [Jansen e Rit](https://doi.org/10.1007/BF00199471) é desse tipo (referência original; o DOI foi conferido no Crossref, mas eu não li o artigo); o simulador liga **uma massa por região do cérebro** (100 regiões do atlas Schaefer) por uma rede de conexões, seguindo [Coronel-Oliveros 2021](https://doi.org/10.1371/journal.pcbi.1008737) (lido por trechos). Os parâmetros desse artigo (ganho, inibição, acoplamento) são os botões do modelo.

**Analogia (não é da fonte):** é como estudar o trânsito de uma cidade com "fluxo de carros por avenida" em vez de seguir cada carro. A analogia falha porque, no cérebro, cada "carro" também muda a avenida.

**O que não dá para dizer:** que o modelo "é" o cérebro. Ele é uma simplificação com parâmetros ajustados, e os próprios autores listam que a excitabilidade foi modulada de forma homogênea e que mapas de receptor seriam o próximo passo.

## 2. De receptor a parâmetro: a regra do projeto é uma hipótese

O projeto usa mapas de PET de receptores ([Hansen 2022](https://doi.org/10.1038/s41593-022-01186-3), lido com profundidade na Rodada 2; licença CC BY-NC-SA 4.0) para variar os parâmetros de região para região, com a regra **parâmetro = base × (1 + k × z)**, em que z é a densidade do receptor padronizada e k é uma constante a explorar. **Não existe fórmula publicada que converta densidade em parâmetro**; a prática é escala linear com parâmetros livres ajustados a dados (resumos de Deco 2018, Gendra 2024 e Zhou e Funck 2026 no caderno, Rodada 8). Duas consequências:

- k é um **intervalo explorado, marcado como hipótese**.
- Para a nicotina, o artigo que mais se aproxima ([Coronel-Oliveros 2022/23](https://doi.org/10.1016/j.neuroimage.2022.119782)) **não achou ganho de ajuste** ao usar o mapa α4β2. O Guia 2, passo 6, explica.

Mesma lógica nos 20 % de variação de GABA e glutamato dos cenários de condições: o tamanho é **hipótese nossa**, sem fonte numérica (Rodada 10).

## 3. O que já foi testado no modelo (e como ler isso)

Estes são experimentos **do nosso modelo**, não achados de literatura (Rodadas 9 e 10; relatórios 004 a 018):

- **O ponto "típico" do v0 estava saturado:** integração perto de 0,99 e pico perto de 5 Hz, fora de alfa. Por si só, isso já diz que o v0 não parece um repouso saudável.
- **Atrasos de condução** (o tempo que o sinal leva entre regiões): abaixo de cerca de 7 ms nada muda; a partir de 8 ms o pico vai para ~8 Hz, mas a sincronia cai bruscamente. O limiar depende do passo de integração, então não é um número de literatura.
- **Plasticidade inibitória (ISP)** ([Coronel-Oliveros 2026](https://doi.org/10.1371/journal.pcbi.1013463), texto completo lido; figuras não vistas): uma regra extra que ajusta a inibição para manter o disparo das células piramidais perto de um alvo ρ. O ρ **não é uma frequência**: ρ baixo dá ondas lentas, intermediário dá alfa e alto dá beta-gama. A regra do simulador bate com a do artigo; o limite inferior da inibição (C4min) **não tem valor no artigo** e quase não muda o resultado.
- **ISP + atrasos de 8 m/s juntos** deram o cenário `rest-experimental`: alfa 0,9, ρ 3,5, pico perto de 9 Hz, sincronia R entre 0,02 e 0,03 e cerca de **95 % da potência em alfa**. O ρ = 3,5 fica **fora** da faixa do artigo (2,0 a 3,0).

**Como comparar a sincronia com a de pessoas:** o parâmetro de Kuramoto empírico de [Williams 2023](https://doi.org/10.1016/j.neuroimage.2023.120318) tem média 0,05 e desvio 0,03 (MEG, 148 regiões, 8 a 12 Hz). O R do modelo (0,02 a 0,03) fica na vizinhança, mas é **comparação, e não validação**: regiões, filtro e reconstrução de fontes diferem. Um R perto de 0,02 está **abaixo** do que o acaso daria para 100 regiões independentes (cerca de 0,089), o que significa que as fases tendem a se cancelar; o Kuramoto não separa isso de fases sem relação (correção da Rodada 9).

## 4. Onde o modelo ainda erra, e por que isso é útil

Uma "discordância" entre modelo e literatura é informação: diz que o mecanismo escolhido, sozinho, não produz o padrão publicado neste modelo. Por isso o projeto mostra o veredito em vez de escondê-lo. Os limites conhecidos hoje:

| Item | O que o modelo faz | O que a fonte diz | Nível da fonte |
| --- | --- | --- | --- |
| Alfa em repouso | ~95 % da potência em alfa | Não achei tabela numérica de fatias de banda para adultos saudáveis | sem fonte numérica (proposta: calcular no conjunto aberto LEMON) |
| Sono profundo (N3) | com ρ baixo, a rede **trava** (R de 0,93 a 0,98) e a amplitude não sobe | o artigo ISP de 2026 ajusta N3 com conectividade **menor**, K = 0,52 contra 1,44 na vigília, e fala só numa frase de "oscilações lentas de alta amplitude" (Fig. 9D, figura não vista) | texto completo, figuras não vistas |
| Nicotina | **baixa** o pico alfa (9,03 para 8,67 Hz) | efeito agudo em pessoas: pico alfa **mais alto**, menos delta e teta, mais beta | só resumo |
| Acetilcolina (mais) | efeito zero (k = 0) por padrão | sem direção clara; menos acetilcolina dá espectro mais lento | só resumo |
| Infância | direção verificada na checagem de EEG | pico mais lento e mais delta e teta relativos | só resumo |
| Fundo 1/f | o modelo não tem | o EEG real tem; a inclinação 1/f não é prova de E/I (Guia 3, passo 5) | texto completo (Chakravarty 2025) |

**A checagem de direção de EEG** (`eeg_check.py` e `eeg_expected.json`) usa como regra: uma mudança só conta se as 3 sementes separarem **e** ela atingir 1 ponto percentual (ou 0,2 Hz no pico). Em 30/12/2026, os vereditos eram: nicotina e sono profundo **discordam**; acetilcolina, **sem direção clara**; infância frontal, **em parte**; infância parietal, **discorda** (relatório 021). **Concordar em direção não valida um cenário:** o tamanho é nosso, as mudanças são pequenas e um mecanismo pode imitar várias condições.

**Analogia (não é da fonte):** é como um termômetro que acerta se "esquentou ou esfriou", mas não diz a temperatura. A analogia falha porque, aqui, até "esquentou ou esfriou" pode ser pequeno demais para valer.

## 5. O que isso significa para a demo e para o TCC

- **Demo:** mostra mecanismos primeiro e deixa visível o veredito de cada condição, inclusive os "discorda". Ela não mostra "regiões que andam juntas", porque, em testes, as sincronias por pares não se repetem entre sementes (correlação de 0,30 a 0,37 em repouso): o mapa seria em grande parte ruído (relatório 021).
- **TCC (Guia 5):** a ideia de testar decodificadores com sinais do simulador precisa de sinais realistas. Os limites acima (95 % alfa, N3 travado, sem 1/f) dizem que, hoje, o sinal sintético é **mais limpo** que o real, e um decodificador que funciona nele pode não funcionar em pessoas.
- **Regra do repositório:** nada de diagnóstico ou conselho médico; hipóteses concorrentes por condição são cenários selecionáveis, não uma verdade.

**Teste a si mesmo:** (a) o modelo concorda em direção com a literatura num cenário; isso valida o cenário? Por quê? (b) Por que o Kuramoto do modelo, 0,02, não deve ser lido como "mais perto de pessoas" que 0,05?

## Gabarito

- (a) Não: o tamanho da mudança é nosso, a mudança é pequena e outro mecanismo poderia dar a mesma direção.
- (b) Porque 0,02 está **abaixo** do acaso de 100 regiões (~0,089), o que indica fases que se cancelam, e o Kuramoto não distingue isso de fases sem relação; e porque o número de regiões, o filtro e a reconstrução diferem dos de Williams 2023.

## Fontes e limites

- Todos os artigos acima estão no [caderno](00-caderno-de-pesquisa.md), com o nível de leitura. Jansen e Rit: DOI conferido no Crossref, artigo não lido. Hansen 2022: lido na Rodada 2.
- Os números do modelo vêm dos relatórios do Claude Code em `docs/handoff/` (004, 005, 015 a 021), que eu li, mas cujos experimentos **não repeti**.
- Este guia envelhece rápido: o código muda a cada rodada. Confira o `status.md` do repositório.

## Conexões com os outros guias

- **Antes:** Guias 1 e 2 (neurotransmissor, receptor, acetilcolina e nicotina), Guia 3 (EEG, BPND, E/I, Kuramoto), Guia 4 (o que a literatura diz por condição).
- **Depois:** Guia 5 (como o simulador entra no TCC) e Guia 6 (mapa de todos os guias).

## Atualização da auditoria de leitura (31/12/2026)
- O artigo Coronel-Oliveros 2021 **não tem atrasos de condução nem velocidade**: o 8 m/s e os atrasos são escolhas nossas. A matriz dele é AAL-90; a nossa é Schaefer-100 só cortical. Os parâmetros do Jansen-Rit batem com `typical.json`.
- No artigo de sono de 2026, **K é parâmetro ajustado** de acoplamento global (não conectividade medida); a conectividade funcional cai no N3 (frase separada). A grade do ajuste é 41 × 41 com K de 0 a 3 e ρ de 2 a 3 Hz. C4,min não tem valor no artigo; o 3,375 é hipótese nossa.
- Valores do executor que são **escolhas nossas, não do artigo** (rotular como hipótese): nicotina α 0,4; acetilcolina α 0,6 e β 0,3; ISP com ρ 3,5 e τ 0,5 (o artigo usa padrões de 2,5 e 2 s). O artigo homeodinâmico (PMC11637364) descreve um mecanismo **relacionado** (dFIC), não “o primeiro artigo do ISP”.
- **Propagação fraca (pedido 023):** nenhum artigo acha mudança de uma região num Jansen-Rit com ISP e atrasos em repouso e mede o alcance. A literatura diz que, com acoplamento baixo, cada nó segue sobretudo a própria entrada. O resultado do 023 é o esperado para um estado pouco sincronizado, mas não prova que o acoplamento está certo; o ISP também pode cancelar o espalhamento por construção. Veredito: indeterminado; ver `docs/handoff/023-answer.md`.
- **Uma rede só (pedido 023):** há fontes para mudança em **uma área** (tDCS reduz GABA em 9–11% no córtex motor, Stagg 2009, 11 pessoas; infusão local em macacos muda banda por banda), nenhuma para uma **rede inteira** com medida de ritmo. Segue como experimento do modelo, marcado como hipótese.
