# Limitations and deviations

- Confidence is MEDIUM because Theorems 2.1 and 2.2 and the subset-mean lemma
  are reconstructed as source-level proof obligations, not formalized in a
  proof assistant.
- The natural ceilings for nonintegral loop counts are explicit here but
  implicit in the paper.
- Claim 4 found a literal small-budget boundary flaw in Theorem 2.2. This
  application fixes constant failure probability and uses a family containing
  an optimum, so its budget grows with k and the witness-family size; it does
  not enter that boundary regime.
- This is proof-certificate evidence, not a finite-scale empirical proxy.
