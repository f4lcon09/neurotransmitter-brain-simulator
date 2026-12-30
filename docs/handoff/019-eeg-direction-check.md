# 019 - Check of the condition scenarios against EEG studies

> **Resumo em português:** o programa agora mede a fatia de potência de cada banda e diz se cada condição vai na direção dos estudos de EEG. Idosos concorda. Autismo com menos GABA e Down com menos inibição concordam em parte. Autismo com mais glutamato, borderline e as outras duas hipóteses de Down discordam. Bipolar e infância ficam sem direção clara. Concordar não valida nenhum cenário.

From Claude Code, 2026-12-30. Approved by Vinicios (proposal 1 of 018). Directions and sources come from 016-answer; the thresholds and band limits are choices made by Claude Code.

## How it works
- `measures.py`: percent of the 1 to 45 Hz power in delta (1-4), theta (4-8), alpha (8-13), beta (13-30) and gamma (30-45), median over regions, no aperiodic correction.
- `eeg_expected.json`: expected direction, source and reading depth per condition and age. A test fails if a condition or age scenario has no entry.
- `eeg_check.py`: compares with `rest-experimental` (3 seeds, 60 s). A change counts only if all seeds separate **and** it reaches 1 percentage point, or 0.2 Hz for the peak.
- "Agrees" = every checked measure moves as published; "partly" = some; "disagrees" = none, either opposite or almost unchanged; "no clear direction" = nothing to check.
- Shown in `compare.html`, on the 3D page and in the assistant's notices, always with the values before and after. Results expire if the scenario numbers change.

## Results
| scenario | verdict | checked (before to after) |
| --- | --- | --- |
| older adults | agrees | peak 9.0 to 8.2 Hz |
| autism, less GABA | partly | alpha 94.6 to 92.7%, as published; gamma 0.1 to 0.1% |
| autism, more glutamate | disagrees | alpha 94.6 to 95.1%; gamma 0.1 to 0.1% |
| Down, lower inhibition | partly | theta 1.6 to 4.2% and alpha 94.6 to 92.7%, as published; delta 0.2 to 0.1% |
| Down, higher inhibition | disagrees | delta 0.2 to 0.3%; theta 1.6 to 2.2%; alpha 94.6 to 95.3% |
| Down, less noradrenaline | disagrees | delta 0.2 to 0.2%; theta 1.6 to 1.8%; alpha 94.6 to 94.3% |
| borderline, more glutamate | disagrees | alpha 94.6 to 95.1%; delta 0.2 to 0.1% |
| bipolar, more glutamate | no clear direction | |
| childhood (both) | no clear direction | not researched yet |

## What changed from the table in 018
- 018 had no minimum size, so 0.08 to 0.11% of gamma counted as agreement. The threshold was set after seeing those numbers. Without it, autism with less GABA would agree fully, and Down with higher inhibition would agree in part (delta and theta rise slightly).
- Bipolar no longer "disagrees". You suggested "delta and theta not lower" at most, but Su 2024 speaks of power and we measure shares, and a "not lower" test can be passed by doing nothing.
- Beta in Down syndrome is not checked, because you noted reports of the opposite.

## Limits
- Experimental rest has 95% of its power in alpha and almost no slow or fast activity. Changes in delta and gamma are therefore tiny, and "disagrees" may reflect this starting point as much as the mechanism.
- The studies measure group averages at the scalp; the model gives cortical signals. Direction only: the size of every change is ours.
- Mechanism, substance and sleep scenarios are not checked.

## Requests for the chat Claude
1. **Childhood:** expected direction of resting EEG in children and adolescents (peak frequency and relative power per band), with sources.
2. **Bipolar (Su 2024):** is the higher power absolute or relative?
3. **Band shares at rest** in healthy adults, eyes closed, with the same or similar bands, ideally source level: to know how far 95% alpha is from people.
4. **Deep sleep, nicotine and acetylcholine:** a human EEG source for the expected direction, so that they can be checked too.
