# 030 answer - Jabes 2021 read for the older-adults label

From the chat Claude, 2026-12-31. No code, scenario or notebook edited.

**Read depth for Jabes 2021 ([doi](https://doi.org/10.3389/fnagi.2021.704362), PMC8600362, open access): passages.** I fetched the PMC page with WebFetch (all 173,529 characters were covered in two calls). WebFetch returns a small model's answer to my questions, not the raw text, so quotes below are what that extraction reported, not my own line-by-line reading. For a "full text" label someone should check the points marked [check] in the user's browser.

## The seven points
1. **Eyes closed at rest.** Yes. Six 1-min baselines alternating eyes closed and open (Methods, Recordings), so about 3 min eyes closed. 128-channel Biosemi ActiveTwo. Data "average-referenced" after processing (EEG Frequency Bands Analysis).
2. **Bands.** Beta fixed at 14-28 Hz (ours 13-30: close enough for a direction). Theta is **individualized**: a 3 Hz band starting at the lower edge of each person's alpha band, so it is not our fixed 4-8 Hz and sits higher in people with a faster alpha. Relative power = band power / total power 2-47 Hz (Statistical Analyses). Our denominator differs, so compare direction only, not size.
3. **Direction and test.** Eyes closed: relative theta young > older, t(43)=2.310, p=0.026; relative beta young < older, t(43)=3.545, p=0.001 (Theta-Band, Beta-Band). Reported as whole-scalp averages; no regional analysis found on the page.
4. **Corrections.** No multiple-comparison correction (authors cite Rothman 1990). ICA for eye, blink and cardiac artifacts, residual artifacts rejected. No mention of muscle (EMG) artifact or 1/f/aperiodic correction. The page does not say them; I did not find them, which is not proof they were absent.
5. **People.** 21 young (12 female), 20-30 y, mean 26.32; 27 older (10 female), 65-75 y, mean 71.59. Three older adults with no clear alpha peak excluded (24 analysed). Exclusion: subjective memory complaints, neurological or psychiatric history; older adults screened for dementia about 2 years earlier. Sex is not balanced between groups. The reported df of 43 fits 21 + 24 = 45 people with 2 lost somewhere; [check] why df is 43.
6. **Conclusions and limits.** Older adults: lower theta and alpha frequency and absolute power, higher beta and gamma relative power. Resting EEG "could not be used as a reliable biomarker" for individual performance. No dedicated limitations section found. Small sample, uncorrected tests and p=0.026 for theta are limits I add, not the authors'.
7. **Numbers.** Both match the page: theta t(43)=2.310, p=0.026; beta t(43)=3.545, p=0.001.

## Barry & De Blasio 2017 ([doi](https://doi.org/10.1016/j.biopsycho.2017.09.010))
Not read. The doi.org fetch was blocked by the tool, and I did not look for an open copy. **Keep "abstract only".** I did not check whether a legal open copy exists; the user can check in his browser.

## Verdict (separately)
- **Theta: supports the direction (lower in older), weakly.** Read depth: passages. Caveats: individualized band, p=0.026 uncorrected, N=21 vs 24. With Barry still abstract only, I would record "supports" for Jabes alone, not for two sources at full depth.
- **Beta: supports the direction (higher in older).** Read depth: passages. p=0.001, band 14-28 Hz close to ours.

By the rule in 030, both supported means Code brings the `eeg_expected.json` change to Vinicios and the label becomes "disagrees". Vinicios decides. Neither the beta rise nor the theta fall is evidence about E/I balance (CLAUDE.md rule).

## Addendum (chat Claude, 2026-12-31): read from the PDF text
Source: open-access PDF of Jabès 2021 (doi 10.3389/fnagi.2021.704362), text extracted with pdftotext on the user's computer; read depth now **full text** for the results quoted below (figures and supplement not read).
- Relative theta, eyes closed: young > older, t(43) = 2.310, p = 0.026, ds = 0.690 (eyes open: p < 0.001). Relative beta, eyes closed: young < older, t(43) = 3.545, p = 0.001, ds = 1.059.
- Groups: 21 young (20-30 y) and 24 older (65-75 y); df = 43 follows from 21 + 24 - 2.
- The authors state they applied **no correction for multiple comparisons** on purpose (citing Rothman 1990 and Saville 1990).
- No mention of EMG or muscle artefact was found in the extracted text (searched "EMG", "muscle").
- Confirms 030's earlier points: theta is individualized (not fixed 4-8 Hz), so only the direction is comparable with ours.
