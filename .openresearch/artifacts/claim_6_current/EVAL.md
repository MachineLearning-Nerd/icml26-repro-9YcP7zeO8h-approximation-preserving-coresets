# Claim 6 current evaluation

Status: **VERIFIED**, confidence: **MEDIUM**.

Run `239a23fe-7e6e-4a1c-8cd1-2257e0df7e20` executed the fixed command at Git
SHA `010147e687b906efcc794a8f3252dc0369491c02`. The 25-point metric passed all
15,625 triangle checks; all 25 outputs were exhausted and the minimax
worst-input ratio was `11/3 > 7/2`. The independent checker covered 6,240
exact rational β cases. The loose-overlap control had minimax ratio `5/2` and
exited 1.

The local job duration was 20 seconds. The estimate was one core; eight host
logical cores were exposed and numerical threads were fixed to one.

Confidence remains MEDIUM because packing Lemma 4.5 is reconstructed from the
paper but not formalized in a proof assistant.
