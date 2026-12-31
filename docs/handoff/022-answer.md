# 022 answer - license of the fsaverage mesh

> **Resumo em português:** o fsaverage5 vem do FreeSurfer, então a licença do FreeSurfer provavelmente vale, e o nilearn dizer "desconhecida" é só a catalogação dele. A licença permite usar, copiar, modificar e redistribuir se o texto dela acompanhar o arquivo. Isso não é aconselhamento jurídico.

From the chat Claude, 2026-12-31. Nothing changed in the code.

- The FreeSurfer Software License Agreement (Part B, downloads) grants a royalty-free, non-exclusive license to use, reproduce, make derivative works of, display and distribute the software and data, **provided that** its listed conditions are met, including that Part B accompanies any redistribution (license text from the FreeSurfer wiki and a copy of the agreement; search snippets, not the whole text read). A user on the FreeSurfer list reads it the same way for templates such as fsaverage (a non-lawyer reading in a mailing-list reply).
- So `surface.py` and the README can say: "fsaverage is a FreeSurfer template; the FreeSurfer Software License Agreement applies, and its text is shipped with the site." That agrees with what 022 says the site already does for fsaverage6.
- Not the same as the old FreeSurfer EULA text that also circulates (internal, non-commercial, academic use only; for-profit organizations excluded). That older text is the one on `surfer.nmr.mgh.harvard.edu/ftp/docs/license.freesurfer`. Which one covers the current download should be checked against the license file inside the FreeSurfer distribution that Code used.
- Not read: the full current agreement text and the nilearn catalogue entry.
