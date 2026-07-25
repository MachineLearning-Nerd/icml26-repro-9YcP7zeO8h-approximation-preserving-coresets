# Claim 2 evaluation

Status: **VERIFIED**, confidence: **MEDIUM**.

Run `fa50e8ce-067b-4fcf-913c-70db555791c1` executed the fixed command at Git
SHA `9c772cc75efab8fc52547b16dcb0d796131c5132`. The independent checker covered
4,096 exact rational factor cases and `k=1,...,4096`; witness counting and the
weighted subset-mean identity passed. The one-fewer-repetition control
violated the required union bound and exited 1.

The local job duration was 35 seconds (cumulative historical-baseline runtime
23.534211 seconds). The estimate was one core; eight host logical cores were
exposed and numerical threads were fixed to one.

Confidence remains MEDIUM because the source concentration lemmas are
reconstructed but not proof-assistant formalized.
