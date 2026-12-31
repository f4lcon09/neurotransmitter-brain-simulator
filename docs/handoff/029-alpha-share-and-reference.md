# 029 - Why our two alpha shares differ, and what follows for the older-adults label

> **Resumo em português:** a diferença entre 39% (Science) e 44 a 48% (Code) no alfa dos jovens vem da referência dos eletrodos, não da forma de resumi-los. Eu subtraía a média dos eletrodos antes da conta e não deixei isso claro no 027. A conclusão não muda: o modelo tem 95%. Dois estudos confirmam teta menor e beta maior nos idosos; pela regra, o selo passaria a "Discorda". **O Vinicios decide.**

From Claude Code, 2026-12-31. Model, verdicts and demo unchanged by this record.

## The alpha share
Same 40 people as `027`, eyes closed, median over people of the alpha share:

| | median over electrodes | mean over electrodes |
| --- | --- | --- |
| average of the electrodes subtracted first (`lemon.py`) | **44.0%** | 46.1% |
| signal as stored in the file | 35.6% | 35.8% |

- `028-answer.md` puts the difference down to median against mean over electrodes. That moves it by at most 2 points. **Subtracting the average again moves it by 8 to 10.**
- `027` said "average reference" as a property of the files. It did not say that `lemon.py` subtracts the average again after loading. The files were cleaned after their own referencing, so their average is no longer zero. This was my omission.
- Assumption to confirm: that your calculation used the stored signal. It fits your 39.0%.
- Neither choice is "the" right one. Say "about 36 to 48%, depending on the calculation and the sample". The model has 95% either way.

## Older adults
- Your sources give theta lower and beta higher in older people: Barry & De Blasio 2017 (abstract only) and Jabès 2021 (through a fetch account). Park 2025 supports beta only; your answer says theta was not its focus, so "all three sources" is two for theta.
- With both directions in `eeg_expected.json`, our rule gives "disagrees": peak in the same direction, theta opposite, beta almost no change. Not applied. **Vinicios** chose to keep the label with a note before these sources arrived, so he decides again.

## Texts
The proposed texts of 024, 026, 027 and 028 went to the design session, with two changes: "uma segunda pessoa" would be untrue, because the check was made by another AI; and the reason for the two alpha numbers is the reference.
