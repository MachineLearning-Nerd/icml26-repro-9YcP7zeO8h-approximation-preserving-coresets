# Claim 3 evaluation

Status: **VERIFIED**, confidence: **MEDIUM**.

Run `27db2d76-b359-4eaf-a1f0-d63b52fabc2d` executed the fixed command at Git
SHA `dc7b9e4f1dc7fef11078feec42fb6622acc479ee`. The derivation and independent
checker exited 0. The checker covered 8,128 exact rational ε values. The valid
star metric passed all 216 triangle inequalities and had lift ratio `16/5`;
the factor-three control exited 1.

Cumulative runtime was 14.162542 seconds (20-second job duration), local
backend, one estimated core, eight host logical cores exposed, numerical
threads fixed to one.

Confidence remains MEDIUM because the internal concentration inequalities of
Lemma 4.2 are not formalized in a proof assistant.
