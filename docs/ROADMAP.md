# Roadmap / Roteiro

Português primeiro, English below. / Portuguese first, English below.

## PT-BR

**Aviso:** este projeto é pesquisa e portfólio. Não faz diagnóstico nem dá orientação médica. Nada aqui é resultado sobre cérebros reais enquanto não houver dados reais: as simulações descrevem o *nosso modelo*, não pessoas.

### Fases
1. **Fase 1: pesquisa e executor (em andamento).** Caderno de pesquisa e guias (`pt-BR/`, `en/`) como fonte dos parâmetros. Executor v0 (rede de massas neurais de Jansen-Rit, atlas de receptores PET) e demo HTML. Cada parâmetro leva valor ou faixa, DOI e nível de leitura; o que for "só resumo" ou "hipótese" aparece como incerto.
2. **Fase 2: simulação com dados externos.** Comparar o modelo com medidas publicadas (por exemplo o Kuramoto empírico de Williams 2023: média 0,05, DP 0,03, MEG, 148 regiões, banda 8 a 12 Hz). Comparação, não meta de ajuste.
3. **Fase 3: sinais próprios (anos).** Comparar simulações com leituras do leitor neural do autor, mais outros sensores quando houver equipamento.

### Estado do modelo (honesto)
- O ponto típico do v0 está saturado (integração ~0,99, pico ~5 Hz, fora de alfa). Atrasos de condução e plasticidade inibitória (ISP) são experimentos em ramos, não cenários.
- Pico em alfa apareceu só junto de sincronia baixa nos testes. ISP + atrasos juntos ainda não foi testado.
- Atrasos ficam desligados por padrão; o limiar de chaveamento depende do passo de integração, então não é um número de literatura.

### Sensores candidatos para a Fase 3 (sugestões, nenhuma decidida)
Pulso/HRV (vestível), atividade eletrodérmica, cinto de respiração, pressão arterial (braço), termômetro de pele, acelerômetro, olhos (EOG ou rastreio ocular), marcadores de contexto, e sincronização de relógios entre aparelhos. Câmera foi só uma ideia.

### Limites
- Aperiodic slope do EEG nunca é prova de equilíbrio E/I.
- Hipóteses concorrentes por condição são cenários selecionáveis, não uma verdade.
- Dados de receptores (Hansen 2022) são mapas de grupo, não individuais, e a licença exige baixar por script, sem guardar no repositório.
- A regra `parâmetro = base × (1 + k × z)` com mapa de receptor é hipótese do projeto; o artigo da nicotina (Coronel-Oliveros) não achou ganho de ajuste com o mapa α4β2.
- Camada didática e demo HTML (tarefa 002) só começam após confirmação do autor.

## EN

**Notice:** research and portfolio project. No diagnosis or medical advice. Until real data exists, nothing here is a finding about real brains: simulations describe *our model*, not people.

### Phases
1. **Phase 1: research and executor (in progress).** Research notebook and guides (`pt-BR/`, `en/`) are the source of parameters. Executor v0 (Jansen-Rit neural-mass network, PET receptor atlas) and an HTML demo. Each parameter carries value or range, DOI and read depth; "abstract only" or "hypothesis" items are flagged uncertain.
2. **Phase 2: simulation with external data.** Compare the model with published measures (for example empirical Kuramoto from Williams 2023: mean 0.05, SD 0.03, MEG, 148 regions, 8 to 12 Hz). A comparison, not a fitting target.
3. **Phase 3: own signals (years).** Compare simulations with the author's neural-reader recordings, plus other sensors once equipment exists.

### Model status (honest)
- The v0 typical point is saturated (integration ~0.99, peak ~5 Hz, not alpha). Conduction delays and inhibitory synaptic plasticity (ISP) are branch experiments, not scenarios.
- An alpha-band peak appeared only together with low synchrony in the tests. ISP plus delays together is untested.
- Delays are off by default; the switching threshold depends on the integration step, so it is not a literature number.

### Candidate Phase 3 sensors (suggestions, none decided)
Pulse/HRV wearable, electrodermal activity, respiration belt, arm blood pressure, skin thermometer, accelerometer, eyes (EOG or eye tracking), context markers, and clock synchronisation across devices. A camera was only an idea.

### Limits
- EEG aperiodic slope is never proof of E/I balance.
- Competing hypotheses per condition are selectable scenarios, not one truth.
- Receptor data (Hansen 2022) are group maps, not individual, and the licence requires fetching by script, not storing in the repo.
- The rule `parameter = base × (1 + k × z)` with a receptor map is a project hypothesis; the nicotine paper (Coronel-Oliveros) found no fit gain from the α4β2 map.
- The teaching layer and HTML demo (task 002) start only after the author confirms.
