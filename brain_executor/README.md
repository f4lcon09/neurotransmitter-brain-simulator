# brain_executor (v0)

> **Simulação educacional. Não é diagnóstico nem conselho médico.** / **Educational simulation. Not a diagnosis or medical advice.**

## Português

Simula a atividade de 100 regiões do córtex, cada uma com um modelo de Jansen-Rit, ligadas por um mapa de conexões real. Mostra o sinal, a força de cada ritmo e o quanto as regiões oscilam juntas.

### Como rodar
Precisa de Python com `numpy` e `scipy`. Rode na pasta principal do repositório:

```
python -m pip install numpy scipy
python -m brain_executor fetch
python -m brain_executor run typical acetylcholine-2021 nicotine-2023
python -m brain_executor sweep
python -m unittest
```

`fetch` baixa cerca de 80 KB do atlas de receptores mais a posição das regiões e a superfície do cérebro (cerca de 570 KB). `run` cria `output/run.html`, e `sweep` cria `output/sweep.html`, com a comparação com o artigo. Cada um leva em torno de um minuto.

### Cenários
Há 21: o típico, um repouso experimental, seis de mecanismo (mais ou menos GABA, glutamato e noradrenalina) e outros de substância, condição, idade e sono. Cada um traz a fonte da direção, como ela foi lida e o que é suposição nossa. `python -m brain_executor compare` roda todos (cerca de 3 minutos), cria `output/compare.html` e deixa todos disponíveis no 3D.

Cenários com o mesmo mecanismo dão o mesmo resultado: o modelo não distingue uma condição da outra e não descreve uma pessoa.

### Checagem com estudos de EEG
O `compare` também mede quanto da potência cai em cada banda (delta, teta, alfa, beta e gama) e diz se cada condição vai na direção que os estudos de EEG descrevem: "concorda", "concorda em parte", "discorda" ou "sem direção clara". A conta parte do repouso experimental. O resultado aparece no relatório, no 3D e nos avisos do assistente. As direções e fontes ficam em `eeg_expected.json`.

Concordar não valida um cenário, e nada disso serve para avaliar uma pessoa.

### Cérebro 3D
Rode `fetch`, depois `run` com os cenários desejados e `python -m brain_executor serve`. Abra `http://127.0.0.1:8000/brain`. As 100 regiões são coloridas pelo sinal ao longo do tempo, pelo tamanho da oscilação, pela ligação com as outras regiões ou pelo mapa do receptor A4B2. A forma é um cérebro médio, não o de uma pessoa.

### Demo pública (em construção)
`python -m brain_executor lemon --data PASTA` baixa (2,2 GB) e mede o EEG aberto de 40 adultos jovens (LEMON) com as mesmas faixas do modelo. Guarda só números do grupo, em `output/people.json`, que a demo usa. Não é uma norma.

`compare`, `python -m brain_executor local` (muda um mecanismo em uma rede só), `python -m brain_executor sizes` (10, 20 e 30%) e depois `python -m brain_executor site` montam as páginas em `output/site`, sem IA e com os resultados já calculados. Para ver: `python -m http.server 8140 -d output/site` e abra `http://127.0.0.1:8140`. Nada foi publicado. No cérebro dá para tocar numa região, ver as cinco conexões mais fortes dela, destacar uma rede, abrir ao meio, girar e aproximar.

### Assistente de IA (opcional)
Responde a perguntas com base nos guias e no caderno deste repositório, e nos resultados da última simulação. Usa a Groq e não precisa de nada além do Python.

1. Crie uma conta e uma chave em [console.groq.com](https://console.groq.com/keys).
2. No Windows, abra "Editar as variáveis de ambiente para sua conta" e crie `GROQ_API_KEY` com a chave. Nunca coloque a chave em arquivos deste repositório.
3. Abra um terminal novo e rode `python -m brain_executor serve`. A página fica em `http://127.0.0.1:8000`, só neste computador.

A pergunta e os trechos escolhidos são enviados à Groq: não escreva dados pessoais. A IA pode errar. Ela cita os trechos usados, e a página avisa quando aparece um link ou número que não está no nosso material, ou quando falta dizer que um trecho é incerto. Esses avisos são buscas simples no texto: podem falhar ou dar alarme falso. Um número tirado de um trecho incerto, sem citação, passa sem aviso.

**Não é um serviço de emergência.** Frases sobre não querer viver mostram os contatos do CVV (188) e não são enviadas à Groq, mas a busca não entende outros idiomas além de português e inglês, erros de digitação, letras separadas nem tudo o que uma pessoa pode querer dizer.

**Memória:** ela lembra as últimas três perguntas enquanto a página está aberta. Nada é guardado sozinho: use "Guardar resposta" ou escreva uma anotação. As anotações ficam em `notes/notes.json`, fora do GitHub, e você pode apagá-las na página. As que combinam com a pergunta são enviadas à Groq, a menos que você desmarque a opção. Elas não valem como fonte.

### O que a v0 mostra
As mudanças bruscas de sincronia aparecem perto de onde o [artigo-base](https://doi.org/10.1371/journal.pcbi.1008737) as relata, mesmo com outro mapa de conexões:

| Parâmetro variado | Artigo | Aqui (entre dois pontos testados) |
| --- | --- | --- |
| α, conexão entre regiões: início | 0,3 | 0,14 a 0,18 |
| α: fim | 0,8 | 0,7 a 0,8 |
| β, inibição local | 0,1 | 0,10 a 0,15 |
| r0, inclinação da resposta | 0,33 | 0,3 a 0,4 |

### O que ela não mostra
- O ponto de partida "típico" é uma escolha nossa. Nele, as regiões ficam quase totalmente sincronizadas (0,99), o que não esperamos de um cérebro em repouso.
- O ritmo fica perto de 5 Hz, abaixo do alfa típico do repouso. O sinal é do córtex, não de uma touca de EEG.
- O tamanho do efeito de cada cenário é hipótese, não medida. O mapa do receptor A4B2 aparece no 3D, mas nenhum cenário o usa (`k` = 0).
- Atrasos entre regiões e inibição que se ajusta sozinha existem como opções. Só o cenário `rest-experimental` as usa; o ponto dele foi achado por tentativa e não valida o modelo.
- Só há córtex. Condições, sexo e idade ainda não entram.

## English

Simulates 100 cortical regions, one Jansen-Rit model each, coupled by a real connectome. It shows the signal, the strength of each rhythm and how much the regions oscillate together. The commands are the ones above, run from the repository root; reports are written to `output/`.

There are 21 scenarios (typical, experimental rest, six mechanisms, and substances, conditions, ages and sleep), each with the source of its direction, how it was read and what is our assumption. `python -m brain_executor compare` runs them all. Scenarios with the same mechanism give the same result: the model does not tell conditions apart.

EEG check: `compare` also measures the share of power in each band and says whether each condition moves in the direction EEG studies describe (agrees, partly, disagrees, no clear direction), starting from experimental rest. It shows in the report, the 3D page and the assistant's notices; directions and sources are in `eeg_expected.json`. Agreement does not validate a scenario, and none of this can assess a person.

3D brain: after `fetch` and `run`, start `python -m brain_executor serve` and open `http://127.0.0.1:8000/brain`. The shape is an average template, not a person's brain.

`python -m brain_executor lemon --data FOLDER` downloads (2.2 GB) and measures the open EEG of 40 young adults (LEMON) with the bands of the model. It saves group numbers only, in `output/people.json`, which the demo uses. Not a norm.

Public demo (in progress, not published): run `compare` and `python -m brain_executor local` (one mechanism changed in one network only) and `python -m brain_executor sizes` (10, 20 and 30%), then `python -m brain_executor site`, which writes static pages to `output/site`; view them with `python -m http.server 8140 -d output/site`.

Optional AI assistant: set `GROQ_API_KEY` ([create a key](https://console.groq.com/keys)) as an environment variable, never in a file here, and run `python -m brain_executor serve` or `python -m brain_executor ask "..." --lang en`. It answers from this repository's guides and the last run. Questions and passages are sent to Groq, so write no personal data; answers can be wrong. The page warns about links and numbers that are not in our material and about missing uncertainty; these are simple text checks that can miss cases. This is not a crisis service: first-person crisis phrases in Portuguese or English show helplines and are not sent to Groq, but misspellings, other languages and indirect wording can be missed. It remembers the last three questions while the page is open. Only what you choose is saved, in `notes/notes.json` (ignored by git); matching notes are sent to Groq unless you untick the option, and they never count as a source.

Sharp synchrony transitions appear near those in the [reference paper](https://doi.org/10.1371/journal.pcbi.1008737), despite a different connectome: α onset 0.14 to 0.18 (paper 0.3), α offset 0.7 to 0.8 (0.8), β 0.10 to 0.15 (0.1), r0 0.3 to 0.4 (0.33).

Limits: the "typical" working point is our choice and is almost fully synchronized (0.99), which we do not expect from a resting brain; the rhythm sits near 5 Hz, below typical resting alpha; the signal is cortical, not scalp EEG; the size of every scenario effect is a hypothesis, and no scenario uses the A4B2 map (`k` = 0); conduction delays and self-adjusting inhibition are options used only by `rest-experimental`, whose working point was found by scanning and does not validate the model; cortex only; no conditions, sex or age yet.

## Technical notes

- Equations and constants: Coronel-Oliveros 2021, Methods. Written from the paper, not from the authors' code. Values, ranges, evidence labels and sources are in `scenarios/*.json`; `extends` inherits another scenario.
- Connectome rows are normalized to sum 1 (equation 4). Noise is scaled by the square root of the step and equals the paper's definition at 1 ms.
- Receptor rule (hypothesis): `parameter = base * (1 + k * z)`, for α and β, with `z` the A4B2 density.
- Integration = Kuramoto order parameter (equation 10). Segregation = best two-way modularity of the phase-locking matrix, our simplification; the paper used graph measures on simulated BOLD.
- Pairwise locking = mean phase-locking value over pairs, with a control that shifts each region in time. Use it next to integration: locked phases that cancel out give integration below the chance level (about 0.09 for 100 regions). Very regular rhythms raise the control.
- Delays: `simulate(..., delays=steps)`; experiment runner `python -m brain_executor.delay_experiment {uniform|distance|alpha}`. Whole steps only. Distances are straight lines between region centers, a stand-in for fibre length.
- Plasticity (`isp=` in `simulate`): C4 follows a target firing rate, equation of Coronel-Oliveros 2026. `c4_min`, the units of C4 and the rate that drives it are open questions (docs/handoff/015).
- Band shares: percent of the 1 to 45 Hz power, median over regions, no aperiodic correction. A change counts in the EEG check if all repetitions separate and it reaches 1 percentage point (0.2 Hz for the peak); band limits and thresholds are our choice.
- The aperiodic slope is a comparable output only, never evidence of E/I balance.

## Data credit

Connectome and receptor map: [Hansen 2022](https://doi.org/10.1038/s41593-022-01186-3), [netneurolab/hansen_receptors](https://github.com/netneurolab/hansen_receptors), CC BY-NC-SA 4.0 (non-commercial). Downloaded on demand, not stored in this repository.

Region centers: [Schaefer 2018](https://doi.org/10.1093/cercor/bhx179), [ThomasYeoLab/CBIG](https://github.com/ThomasYeoLab/CBIG), MIT. Also downloaded on demand.

Brain surface: fsaverage5, made with [FreeSurfer](https://surfer.nmr.mgh.harvard.edu/), from the copy in [nilearn](https://nilearn.github.io/dev/modules/description/fsaverage.html), which lists its license as unknown. Downloaded on demand and never stored here.

Shape of the public site: one anonymous volunteer of [ds000114](https://doi.org/10.18112/openneuro.ds000114.v1.0.2) (CC0), drawn on FreeSurfer's fsaverage6 mesh (FreeSurfer license, whose text goes with the site). Drawing only; the simulation uses group data. Also downloaded on demand.
