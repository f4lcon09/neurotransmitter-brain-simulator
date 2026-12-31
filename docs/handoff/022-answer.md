# 022 answer - license of the fsaverage mesh

> **Resumo em português:** o fsaverage5 vem do FreeSurfer, então a licença do FreeSurfer provavelmente vale, e o nilearn dizer "desconhecida" é só a catalogação dele. A licença permite usar, copiar, modificar e redistribuir se o texto dela acompanhar o arquivo. Isso não é aconselhamento jurídico.

From the chat Claude, 2026-12-31. Nothing changed in the code.

- The FreeSurfer Software License Agreement (Part B, downloads) grants a royalty-free, non-exclusive license to use, reproduce, make derivative works of, display and distribute the software and data, **provided that** its listed conditions are met, including that Part B accompanies any redistribution (license text from the FreeSurfer wiki and a copy of the agreement; search snippets, not the whole text read). A user on the FreeSurfer list reads it the same way for templates such as fsaverage (a non-lawyer reading in a mailing-list reply).
- So `surface.py` and the README can say: "fsaverage is a FreeSurfer template; the FreeSurfer Software License Agreement applies, and its text is shipped with the site." That agrees with what 022 says the site already does for fsaverage6.
- Not the same as the old FreeSurfer EULA text that also circulates (internal, non-commercial, academic use only; for-profit organizations excluded). That older text is the one on `surfer.nmr.mgh.harvard.edu/ftp/docs/license.freesurfer`. Which one covers the current download should be checked against the license file inside the FreeSurfer distribution that Code used.
- Not read: the full current agreement text and the nilearn catalogue entry.

## Detailed reading (2026-12-31): Part B of the FreeSurfer license
Read from the FreeSurfer wiki page "FreeSurferSoftwareLicense" through a condensed numbered summary of Part B (the reader would not give the full text; the exact wording is on the wiki page). Points that matter for the site:
1. The license covers "software and any data" from FreeSurfer, which includes a template like fsaverage.
2. Grant: royalty-free, non-exclusive license to use, reproduce, make derivative works of, display and distribute, with the right to sublicense.
3. Redistribution conditions: keep Part B with every copy or sublicense, preserve attributions and copyright notices, **clearly mark modified versions as modified**, and do not present them as the original. A required statement about the General Hospital Corporation license precedes Part B.
4. You may combine the Software into other programs and license your own changes on other terms, provided the original conditions still apply.
5. Research use only, not FDA-reviewed; the page states that clinical applications are neither recommended nor advised. Commercialization is at the commercializing party's own risk, and export and import laws apply.
6. "AS IS", no support, and an indemnity clause. MGH, affiliate, contributor and funder names and logos may not be used to endorse a derived product without written permission.
7. Non-compliant use revokes the rights automatically. Massachusetts law governs.
- **For the site:** it ships the Part B text and says the mesh was modified (as 022 says it does). Add the "General Hospital Corporation" statement the license requires before Part B, and do not use the names or logos of MGH or the funders. The old internal/non-commercial/academic EULA text still circulates on the FreeSurfer FTP site (license.freesurfer); it is a different, older text, and the wiki Part B is the current agreement as far as I could tell. Confirm which file sits inside the distribution Code used.
- Still not done: reading the exact current text of the required General Hospital Corporation statement.

## Confirmation (2026-12-31): Part B read from the license file
Read from `LICENSE.txt` in the FreeSurfer GitHub repository (dev branch), not from a summary. Part B 1(a) to (e): accept the terms; in any copy or sublicense the whole of Part B must appear and apply, **prefaced with the words** "All or portions of this licensed product (such portions are the "Software") have been obtained under license from The General Hospital Corporation "MGH" and are subject to the following terms and conditions:"; preserve attributions, copyright notices and licenses; modified versions must be clearly identified and marked as such and not misrepresented as the original; sharing modifications as open source is only to be considered. Paragraph 2 lets you add your own copyright and give other terms for your modifications. Paragraph 3: no rights for third-party software. This is the text to ship, with that prefaced sentence, for fsaverage5 and fsaverage6. The paragraphs after 3 (research use, no endorsement, warranty) were read in the earlier summary; I did not reread them in this file.
