# Neurotransmitter Brain Simulator: research base

**Português:** base de pesquisa (Fase 1) de um simulador e analisador cerebral de neurotransmissores. Reúne um caderno de pesquisa e sete guias didáticos, com a fonte e o nível de leitura de cada achado.
**English:** research base (Phase 1) for a brain neurotransmitter simulator and analyzer. It holds a research notebook and seven teaching guides (Guide 6 is Portuguese only), with the source and reading depth of each finding.

> Status: simulation engine v0 built (see [brain_executor](brain_executor/README.md)); the HTML demo is built but not published. This material is educational and is **not medical advice**; it does not diagnose or describe any individual person.

## Contents

| # | Português (`pt-BR/`) | English (`en/`) |
|---|---|---|
| 0 | [Caderno de pesquisa](pt-BR/00-caderno-de-pesquisa.md) | [Research notebook](en/00-research-notebook.md) |
| 1 | [Guia 1: do neurônio ao sentimento](pt-BR/01-guia-neuronio-ao-sentimento.md) | [Guide 1: from neuron to feeling](en/01-guide-neuron-to-feeling.md) |
| 2 | [Guia 2: neurotransmissores, hormônios e receptores](pt-BR/02-guia-neurotransmissores-hormonios-receptores.md) | [Guide 2: neurotransmitters, hormones and receptors](en/02-guide-neurotransmitters-hormones-receptors.md) |
| 3 | [Guia 3: como medir o cérebro](pt-BR/03-guia-como-medir-o-cerebro.md) | [Guide 3: how the brain is measured](en/03-guide-measuring-the-brain.md) |
| 4 | [Guia 4: condições e nível de evidência](pt-BR/04-guia-condicoes-e-nivel-de-evidencia.md) | [Guide 4: conditions and level of evidence](en/04-guide-conditions-and-evidence-level.md) |
| 5 | [Guia 5: IA e interfaces cérebro-computador](pt-BR/05-guia-ia-e-interfaces-cerebro-computador.md) | [Guide 5: AI and brain-computer interfaces](en/05-guide-ai-and-brain-computer-interfaces.md) |
| 6 | [Revisão da Fase 1 (v2) e mapa dos guias](pt-BR/06-revisao-fase1-v2.md) | (Portuguese only) |
| 7 | [Guia 7: o modelo e seus limites](pt-BR/07-guia-o-modelo-e-seus-limites.md) | [Guide 7: the model and its limits](en/07-guide-the-model-and-its-limits.md) |

## How to read the evidence labels

Each cited paper carries a label for how deeply it was read: only the abstract, open text read in parts, open text not yet read in depth, or reading level not recorded. Analogies are marked as the author's own and are not from the sources. Numbers should be checked against the paper before reuse.

## Phases

1. Research, simulation engine and HTML demo (current: engine v0 done, demo next).
2. Simulation with external data.
3. Comparison with signals from a consumer neural reader.

The material was drafted with AI assistance (Claude) and has not been peer reviewed.

## Licenses / Licenças

**Português:** o **código** (`brain_executor/`, `tests/`, `design/`) usa a licença [MIT](LICENSE). Ela não cobre o que vem de outras fontes:
- os dados derivados do mapa de conexões de Hansen 2022 seguem a CC BY-NC-SA 4.0 e os termos do Human Connectome Project ([detalhes](brain_executor/DATA-LICENSE.txt));
- a malha do FreeSurfer, a forma do cérebro e as letras do site têm termos próprios, citados na página Método;
- os **textos** da pesquisa e dos guias (`pt-BR/`, `en/`, `docs/`) ainda não têm licença escolhida.

**English:** the **code** (`brain_executor/`, `tests/`, `design/`) is under the [MIT](LICENSE) license. It does not cover what comes from other sources:
- data derived from the Hansen 2022 connection map follow CC BY-NC-SA 4.0 and the terms of the Human Connectome Project ([details](brain_executor/DATA-LICENSE.txt));
- the FreeSurfer mesh, the shape of the brain and the fonts of the site have their own terms, named on the Method page;
- the research **texts** and guides (`pt-BR/`, `en/`, `docs/`) have no license chosen yet.
