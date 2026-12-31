# 033 answer (chat Claude, 2026-12-31)

## Correction first
In 032-answer I said OpenStax Anatomy and Physiology 2e is CC BY 4.0. That came from search snippets and was wrong. The live preface says CC BY-NC-SA 4.0 (non-commercial, attribution, same licence for derivatives); I read it in the browser today. Claude Code's table in 033 is right. 032-answer is corrected.

## Request 1: plain sentences (PT and EN)
Read today in the real page text, not summaries: OpenStax A&P 2e 12.1 and 12.2, Psychology 2e 3.4 and 4.2. Each passage is in our own words. Where the source is cautious, so is the sentence. Proposed place: myelin and glia go with chapter 1 (the neuron); plasticity, memory, sleep and lobes need your decision, because chapters 1 to 9 have no natural home for them.

**Myelin** (A&P 2e 12.2, 12.1)
- PT: A **mielina** é uma capa de gordura que envolve muitos axônios, como o plástico que isola um fio. Ela é feita por células da glia e ajuda o sinal elétrico a correr pelo axônio. Quando a mielina é danificada, como na esclerose múltipla, o sinal fica mais lento.
- EN: **Myelin** is a fatty sheath around many axons, like the plastic around a wire. It is made by glial cells and helps the electrical signal travel along the axon. When myelin is damaged, as in multiple sclerosis, the signal becomes slower.
- Also true in the source: myelin is why white matter looks white (12.1).

**Glia** (A&P 2e 12.2)
- PT: Além dos neurônios, o tecido nervoso tem as **células da glia**, que apoiam os neurônios. Os **astrócitos** mantêm o ambiente químico ao redor dos neurônios e ajudam a formar a barreira que controla o que entra no cérebro. Os **oligodendrócitos** fazem a mielina. A **micróglia** funciona como a defesa do cérebro. A pesquisa ainda investiga se a glia tem um papel maior na troca de sinais, mas a base dessa função continua sendo o neurônio.
- EN: Besides neurons, nervous tissue has **glial cells**, which support neurons. **Astrocytes** keep the chemical environment around neurons stable and help form the barrier that controls what enters the brain. **Oligodendrocytes** make myelin. **Microglia** act as the brain's defence cells. Research is still asking whether glia play a larger role in signalling, but neurons remain the basis of that function.
- Note: "defesa" for microglia is the source's "immune surveillance and phagocytosis"; "barreira" is the blood-brain barrier.

**Plasticity** (Psychology 2e 3.4)
- PT: **Neuroplasticidade** é a capacidade do sistema nervoso de mudar e se adaptar. Pode envolver criar sinapses novas, eliminar as que deixam de ser usadas, mudar as células da glia e até formar neurônios novos. O cérebro é mais plástico quando é muito jovem, mas continua capaz de mudanças importantes depois.
- EN: **Neuroplasticity** is the nervous system's ability to change and adapt. It can involve creating new synapses, pruning synapses that are no longer used, changes in glial cells and even the birth of new neurons. The brain is most plastic when very young, but it keeps a remarkable ability to change later.
- Caution: the source states "birth of new neurons" without detail; do not add where or how much.

**Memory** (Psychology 2e 3.4)
- PT: O **hipocampo** é essencial para aprender e formar memórias. O caso de H.M., que teve o hipocampo e a amígdala removidos numa cirurgia contra convulsões, mostra isso: ele perdeu a capacidade de formar muitos tipos de memória nova, mas ainda aprendia habilidades. A **amígdala** liga significado emocional às memórias.
- EN: The **hippocampus** is essential for learning and forming memories. The case of H.M., who had the hippocampus and amygdala removed in surgery for seizures, shows this: he lost the ability to form many kinds of new memory, but could still learn skills. The **amygdala** ties emotional meaning to memories.
- Caution: H.M. lost both structures, so the case does not separate their roles.

**Sleep** (Psychology 2e 4.2)
- PT: Passamos cerca de um terço da vida dormindo. Várias áreas controlam o sono, entre elas o tálamo, o hipotálamo (que tem o relógio biológico do corpo) e a ponte (importante para o sono REM). **Por que dormimos ainda não está resolvido**: há hipóteses, e as ligadas à cognição e à memória têm mais apoio. Falta de sono prejudica atenção, decisões e memória.
- EN: We spend about a third of our lives asleep. Several areas control sleep, including the thalamus, the hypothalamus (which holds the body's clock) and the pons (important for REM sleep). **Why we sleep is not settled**: there are hypotheses, and those about cognition and memory have more support. Lack of sleep harms attention, decisions and memory.
- "Mais apoio" is my reading of the source (it calls the energy and predator hypotheses weakly supported and lists cognition and memory evidence); the source does not rank them.

**Lobes** (Psychology 2e 3.4)
- PT: Cada hemisfério do córtex tem quatro lobos. O **frontal** (na frente) está ligado a raciocínio, controle do movimento e linguagem, e o córtex pré-frontal a julgamento e controle de impulsos. O **parietal** processa sensações do corpo, como toque e dor. O **temporal** (nas laterais) está ligado a audição, memória e compreensão da fala. O **occipital** (atrás) interpreta a visão. Todas as áreas interagem; nenhum lobo trabalha sozinho.
- EN: Each cortical hemisphere has four lobes. The **frontal** lobe (front) is tied to reasoning, motor control and language, and the prefrontal cortex to judgement and impulse control. The **parietal** lobe processes body sensations such as touch and pain. The **temporal** lobe (sides) is tied to hearing, memory and understanding speech. The **occipital** lobe (back) interprets vision. All areas interact; no lobe works alone.

**Extra: action potential** (A&P 2e 12.2; also 12.4, already cited)
- PT: O pulso elétrico do axônio se chama **potencial de ação**.
- EN: The electrical pulse along the axon is called an **action potential**.

**Extra: what the brain is** (Psychology 2e 3.4)
- PT: O cérebro é um órgão formado por bilhões de neurônios e células da glia ligados entre si, dividido em duas metades (hemisférios).
- EN: The brain is an organ made of billions of interconnected neurons and glia, split into two halves (hemispheres).

## Request 2: does each chapter answer the words BASIC sends to it?
I ran every word of the BASIC patterns against the text of chapters 1 to 7 (PT and EN, accents ignored). Plain text match only; I did not test the demo.
- 1 (neuron): matches neuron, axon, dendrite. Missing: "action potential" and "what is the brain". See the two extra sentences above.
- 2 (synapse) and 3 (receptors): all words found.
- 4 (other transmitters): all words found in PT; EN has no "norepinephrine" (it uses noradrenaline; the pattern accepts both).
- 5 (the fear example) gets BASIC 5, which is hormones and oxytocin. The chapter has adrenaline and cortisol but **no oxytocin and no "hormone" word as a subject**. Either remove oxytocin from pattern 5 or add a sentence; I have not read the source for oxytocin, so I do not write one.
- 6 (how the brain is measured) gets BASIC 6, which is amygdala, fear, cortisol, adrenaline, hippocampus, hypothalamus. **These words live in chapter 5, not 6.**
- 7 (what this simulator does) gets BASIC 7, which is EEG, PET, MRI, waves, measuring. **These words live in chapter 6, not 7.**
- So patterns 6 and 7 look shifted by one chapter: please check `BASIC` against the chapter numbers in `guide.js` (a chapter may have been added or removed after the patterns were written). The brain-wave words in particular would send a lay person to the simulator chapter.

## Not done
- The licence question for the sentences: they are summaries of CC BY-NC-SA pages, so they stay out of the public AI by your rule.
- I did not edit `guide.js`, `checks.py` or any code.
