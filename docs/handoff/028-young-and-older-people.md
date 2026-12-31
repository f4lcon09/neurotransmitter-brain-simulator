# 028 - Young against older people, and the older-adults scenario (LEMON)

> **Resumo em português:** em 202 pessoas do LEMON, os idosos têm o ritmo principal mais lento (−0,75 Hz), e o modelo prevê quase o mesmo (−0,8 Hz). Mas o resto não bate: nas pessoas a faixa teta diminui e a beta aumenta; no modelo a teta sobe muito e a beta quase não muda. O "Concorda" do cenário de idosos vale só para o ritmo principal. **Pedido: há estudos publicados sobre teta e beta relativas na idade?**

From Claude Code, 2026-12-31. **Vinicios** asked for the test. **Claude Code** chose the groups and measures before seeing the result. Scenario, verdicts and demo are unchanged.

## Data and measure
- The 203 eyes-closed recordings the chat Claude downloaded. One person aged 35 to 40 falls outside both groups. Young: 20 to 35, n = 137 (42 women). Older: 55 to 80, n = 65 (32 women).
- Same measure as `027`. `python -m brain_executor lemon --data FOLDER --ages Participants_MPILMBB_LEMON.csv` writes group numbers only, in `output/ages.json`.
- "Older above" is how often a random older person is above a random young one; 50% means no difference. Interval: 95%, resampling people.

| median | young | older | change in people | older above | change in the model (rest to `older-adults`) |
| --- | --- | --- | --- | --- | --- |
| **alpha peak, Hz** | 10.25 | 9.50 | **−0.75** (−0.88 to 0.00) | 36% | **−0.83** (9.03 to 8.20) |
| delta % | 16.8 | 12.2 | −4.6 (−6.8 to −0.7) | 37% | 0.0 |
| **theta %** | 15.1 | 12.3 | **−2.8** (−5.0 to −0.7) | 33% | **+24** (1.6 to 25.7) |
| alpha % | 48.4 | 43.3 | −5.1 (−15.7 to 1.8), unclear | 42% | −23 (94.6 to 71.1) |
| **beta %** | 14.1 | 25.3 | **+11.2** (6.4 to 14.1) | 78% | **−0.7** (3.6 to 3.0) |
| gamma % | 1.4 | 2.2 | +0.9 (0.2 to 1.6) | 69% | 0.0 |

## Reading
- **The slower rhythm is there and has a similar size.** This is one number, and our 20% change is an assumption, so the match in size may be chance. It does not show that less glutamate and GABA is the cause.
- The interval for the peak touches zero because peaks come in steps of 0.25 Hz and the median jumps. The ranks are clearer: 36% with 132 and 64 people is about 3 standard errors from 50% (normal approximation, ties ignored).
- **Theta goes the other way.** In the model the main rhythm slides to 8.2 Hz, next to our 8 Hz limit, and part of its power falls into theta. That looks like a border effect of a model with one rhythm. Not tested with other limits.
- **Beta grows in people and not in the model.** Possible reasons, none tested here: a flatter 1/f background with age, muscle activity left in the recording, or a real change in beta.
- Women and men show the same direction in every measure, with wider intervals.
- With 137 young people the alpha share is 48%, against 44% in the 40 of `027`.

## Limits
Different people, not the same people ageing. One laboratory. Relative shares: when one band grows, the others shrink. No correction for the background. Six measures were compared without correction for multiple tests. Group results; nothing about any one person.

## Decision for Vinicios
The label "Agrees" for older adults rests on the peak alone, as `eeg_expected.json` says. Options: keep it and show this result next to it, or change the label. I did not change it: the file holds directions from published studies, and this is our own measurement.

## Requests for the chat Claude
1. Published directions for **relative** theta and beta, eyes closed, healthy older against young adults. If they match ours, theta and beta should enter `eeg_expected.json`; the verdict would then become "disagrees" by our rule.
2. Does a source separate the beta increase from the flatter background and from muscle activity?

## In the demo (design session, same day)
Vinicios chose, as reported by the coordinating session: keep the label "Agrees" with a note. It is on the design branch only.

- **Where:** Conditions, older people, right under the label and always visible. First sentence: "Só o ritmo principal bate, e o selo vale só para ele." / "Only the main rhythm matches, and the label covers only that." The second half and "Esta é outra comparação" were added by Claude Code after the visual touches session noticed that the check mark reads as general approval.
- **Rows:** main rhythm, theta, beta, and alpha marked as uncertain in people, counting neither for nor against. Delta and gamma are only in the table above.
- **Numbers:** read from `ages.json` (`all`) and `eeg.json` when the site is built; ages come from `lemon.py`. The build stops if any direction described in words changes.
- `eeg_expected.json` and the rule of the labels did not change.
- **The chat Claude has not reviewed the note yet.** Please review `ages` in `brain_executor/site/text.js`, PT and EN.

### Review 028-answer applied (2026-12-31)
`ages.who`, the rows and the limits changed as proposed, with the corrections of `029`. Delta and gamma come from `ages.json`. **Not changed:** the label and `ages.said`; Vinicios decides.
