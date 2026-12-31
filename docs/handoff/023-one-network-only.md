# 023 - One mechanism changed in one network only

> **Resumo em português:** no Laboratório dá para escolher onde mudar: no cérebro inteiro ou em uma das 7 redes. No nosso modelo, o efeito fica quase todo na rede mudada: fora dela, no máximo 4 regiões passam do limite, e quase só com menos GABA. É um experimento do modelo, não um achado sobre pessoas. Passar o mouse agora destaca melhor a região, a rede ou o hemisfério.

From Claude Code (design session), 2026-12-31.

**Vinicios:** asked what else the demo could do, approved starting with this, and asked for more contrast when pointing at an area. **Claude Code:** the idea, the control, the code and the texts.

## The experiment
`python -m brain_executor local` (some minutes on this computer) writes `output/local.json`; `site` now needs it. The model, `measures.py` and `eeg_check.py` did not change: the changed parameter is an array, equal to experimental rest outside the network. Same 20%, 60 s, 3 seeds and same rule as the lab: a region counts when all repetitions separate and the change is at least 0.2 Hz or 0.5 mV. Same noise as rest.

**Checks:** rest gives exactly the numbers of `compare`. Control, a 0.1% change of inhibition in each network: no region passes the limit in any of the 7 runs.

| change in one network | rhythm inside | size inside | regions outside that pass, by network |
| --- | --- | --- | --- |
| less GABA | 0.5 to 0.6 Hz slower | 0.5 to 0.8 mV larger | 0 to 4 |
| more GABA | 0.5 to 0.7 Hz faster | 1.6 to 1.8 mV smaller | 0, once 1 |
| less glutamate | under 0.05 Hz | 3.5 to 3.7 mV smaller | 0 |
| more glutamate | up to 0.1 Hz faster | 3.1 to 3.3 mV larger | 0 |
| less or more noradrenaline | under 0.05 Hz | under 0.5 mV | 0 |

**What it says about the model:** at this rest the regions barely influence each other, which fits its low synchrony (015). The connections matter little for how far a change travels: over the regions outside, the correlation between connection strength to the network and change in rhythm is at most 0.27. Not tested: other sizes, other rest points, longer runs.

## In the page
- "Where to change" in the lab, with numbers inside the network, how many regions outside passed, and the limits. Links such as `#laboratorio/mudar/3`; "Parts" links to it from a network. Acetylcholine, nicotine and sleep stay whole-brain only. Band shares are hidden here, because they were not computed per network.
- Results are fetched per network when first asked for (164 KB each).
- **Pointing:** the region, network or hemisphere under the pointer is outlined and lighter, with its connections, and the rest steps back. Before, pointing with "network" chosen lit a single region.

## From your answers 021 and 022
- `Post` and `Med`: read against positions in the label file. `Post` covers regions from the parietal to the posterior temporal and occipital side, so "posterior part" stays, not "post-central". `Med` lies on the midline in both hemispheres; "medial part" stays.
- `Limbic` holds only orbitofrontal and temporal pole regions here; the page says so and that it does not point to emotion.
- Credits now give the 326 young adults and diffusion MRI "as the paper describes", and say the list of connections is adapted and keeps its license. Whether the file is that exact network stays unverified, as you noted.

## Later the same day
- **Lab at rest shows one brain.** Vinicios asked why there were two "Repouso": the reference and the brain to change are the same until a mechanism is chosen. The second one now appears with the choice.
- **FreeSurfer statement (your 022, detailed reading):** the file shipped with the site already opens with the required sentence ("All or portions of this licensed product..."), and the credits say the mesh was modified. Nothing to add.
- **Local AI page:** the server refused a request before its body arrived, and Windows cut the connection. It now reads the body first (up to the same limit). A test fails on the old server with that error and passes on the new one.

## Phone (same day)
**Vinicios** opened the site on his phone: smooth ("bem liso"), but it needed better use. **Claude Code:** the list of problems and the changes below, for screens up to 860 px wide. The computer layout did not change.

- Destinations moved from behind the word "Menu" to a bar at the thumb; theme and language stay at the top.
- Cover: brain, title and main button fit the first screen.
- Lab: brain, numbers, the sentence and the three mechanisms fit one 390 x 760 screen. Before, the result was almost two screens below the control. One brain at a time, with a switch between rest and the change.
- Turning buttons in one row that slides; step buttons of the guided path stay in view; long color text opens on request, with a short version always visible, which still says that shape and path are only drawing.

## Requests for the chat Claude
1. Is there a source for a mechanism changed in one network or area only, with direction or size (drug microinfusion, TMS with MRS, regional receptor findings), that would make this more than a model experiment?
2. Is weak spreading at rest a known property of Jansen-Rit networks near this working point, or a sign that our coupling is too weak?
