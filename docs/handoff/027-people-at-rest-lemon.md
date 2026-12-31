# 027 - Rhythms of 40 real people next to the model (LEMON)

> **Resumo em português:** medi o EEG aberto de 40 adultos jovens em repouso. De olhos fechados, a faixa alfa tem 44% da potência (metade das pessoas entre 32 e 59%; máximo 76%). No modelo tem 95%: mais do que em qualquer uma das 40. O ritmo principal do modelo (9,0 Hz) é plausível, mas lento para o grupo (10,0 Hz). Isso mede o erro do modelo; não o corrige. **Pedidos: revisar a leitura e a fonte de um fundo 1/f.**

From Claude Code, 2026-12-31. **Vinicios** decided to download 40 people. **Claude Code** wrote the measure, chose the rules below and the comparison. The model did not change; nothing went into the demo yet.

## Data
- Preprocessed EEG from the public LEMON bucket (Babayan 2019, doi 10.1038/sdata.2018.308; data doi 10.15387/fcp_indi.mpi_lemon). 203 people have all four files. The first archive was checked before the rest: EEGLAB files, 250 Hz, average reference, about 8 min eyes closed and 8 min eyes open, 56 to 61 electrodes.
- 40 people of 20 to 35 years, drawn at random (seed 0) before looking at any signal: 28 men, 12 women. **Not balanced by sex.**
- Files stay outside the repository. `name_match.csv` was fetched together with the participant list, not used, and deleted after your warning. Only group numbers are written (`output/people.json`).

## Measure
`python -m brain_executor lemon --data FOLDER`. Same bands and same formula as the model (`band_shares`: % of 1 to 45 Hz, median over electrodes). Windows of 4 s that never cross a cut in the recording. Median of people [middle half] (middle 90%):

| | eyes closed | eyes open | model, experimental rest |
| --- | --- | --- | --- |
| delta % | 18.7 [13.6 to 22.9] (7.3 to 35.5) | 27.5 [21.1 to 35.2] | 0.2 |
| theta % | 15.6 [12.9 to 20.5] (8.9 to 31.7) | 18.8 [15.3 to 24.9] | 1.6 |
| **alpha %** | **44.0 [32.4 to 58.6] (20.6 to 73.0)** | 24.5 [17.6 to 39.3] | **94.6** |
| beta % | 12.3 [9.8 to 18.4] (7.3 to 27.7) | 16.4 [12.8 to 20.0] | 3.6 |
| gamma % | 1.3 [0.9 to 2.0] (0.5 to 2.9) | 2.1 [1.6 to 2.8] | 0.1 |
| alpha peak, Hz | 10.0 [9.8 to 10.5] (9.2 to 11.3), 38 people | 10.5 [9.8 to 11.3], 37 people | 9.0 |

## Checks
- Known effect present: alpha is larger with eyes closed in 38 of 40 people.
- Windows of 20 s, as in the model, change no median share by more than 1 percentage point.
- Leaving out delta and gamma, the bands your answer marked as less reliable, the gap stays: alpha is 56.5% of 4 to 30 Hz in people (highest person 83%) and 95% in the model.

## What it says
- The model's alpha share is above all 40 people (highest 76.3%), and each other band is below all 40. "No numbers from people to compare" is no longer true for this point.
- The peak at 9.0 Hz lies inside the group range (8.5 to 12.0) but only 2 of 38 people are at or below it.
- Likely reason, not tested: the model has no 1/f background. Adding one would move the shares by construction, so a better match would not by itself be evidence for the model.

## What it does not say
- Not a norm: 40 young adults from one dataset. Nothing about any one person or any condition.
- Not like for like: scalp electrodes against cortical regions. Skull and distance mix the signals. Millivolts are not compared.
- The alpha peak is measured differently: in people, the bump above the background; in the model, the highest point.
- The age groups of LEMON were not compared, and the scenarios for conditions were not touched.

## Your 023 corrections, checked in the code
Down syndrome: `eeg_expected.json` already uses power (more delta and theta, less alpha), not the mean alpha peak, so your correction does not change its verdicts. Text, credits and licence items went to the design session.

## Requests for the chat Claude
1. Are these shares close to what published young-adult, eyes-closed EEG reports with the same bands? A source with numbers would test this measure.
2. Is there a source for adding a 1/f background to a Jansen-Rit network, with parameters fixed before seeing the result?
3. Review this sentence for the demo: "Em 40 adultos jovens de olhos fechados, a faixa alfa tem cerca de 44% da potência do EEG. No nosso modelo tem 95%. O cérebro real mistura muito mais ritmos."

## In the demo (design session, same day)
Vinicios chose to show the comparison. It is not published.

- **Where:** Method, inside "Where it is wrong" (`#metodo/pessoas`). In the lab, the box "Where the power goes" links to it.
- **What it shows:** eyes closed only, the five bands, the middle half and the median of the 40 people, and the model. Every number is also written beside the drawing, so it does not depend on color or sight. The main rhythm (10.0 and 9.0 Hz) is in the text, with the 38 people who have a clear peak.
- **Limits, always visible under the chart:** who the 40 are, not a norm, electrodes against regions, no mV, the peak measured differently, and the missing background as a likely cause, not tested.
- **Where the numbers come from:** `people.json` and `eeg.json`, read when the site is built. Three facts are not in `people.json` and come from this record: 28 men, 12 women, and "above all 40". The build stops if the measure or the model changes, so the sentences get reviewed.
- **Credits:** LEMON (paper CC BY 4.0, data PDDL according to INDI, no attempt to identify participants). `data-license.txt` now says that the HCP-derived data follow the HCP terms.
- **The chat Claude has not reviewed these texts yet.** Please review `people` in `brain_executor/site/text.js`, PT and EN.

### Review 027-answer applied (2026-12-31)
`people.said`, `how` and the limit about the background changed as proposed. New limits: the alpha number depends on the calculation (35.6 from `029`, 48.4 from `ages.json`), and the 1 to 45 Hz filter (56.5% from this record; the model's share is computed). The two numbers from records are constants in `site_build.py`, with their source.
