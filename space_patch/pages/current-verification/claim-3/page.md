# Claim 3 — Arbitrary-metric APC

Status: **VERIFIED**. Confidence: **MEDIUM**.

## Exact contract and assumptions

Theorems 1.3 and 4.1 (`S1.Thmtheorem3`, `S4.Thmtheorem1`) quantify over every
finite metric `(X,d)`, every input `P⊆X`, valid k, and ε. Algorithms 4 and 5
must construct an `Õ(kε^-2)` coreset and lift any α-approximate coreset
solution to an `α(4+ε)` solution with constant probability.

The certificate follows Algorithm 4's iterative SENSAMPLE construction and
Algorithm 5's nearest-support lifting; it does not replace either with a
nearby algorithm.

## Proof certificate and observed evidence

Set `η=ε/(8+ε)`. The exact chain is

`cost(P,S′) ≤ 4(1+η)/(1-η) α OPT(P) = α(4+ε)OPT(P)`.

The per-round accuracy and failure series, the budget
`Γ=Ckη^-2 log(k/η)`, and the reverse iterated-log construction give final
size `ΓB²=O(kε^-2 log(k/ε))`. The implementation checks the exact factor
identity independently over 8,128 rational ε values.

A valid six-point star metric provides the mechanism control: mapping the hub
to a nearest leaf changes cost from 5 to 16, ratio `16/5`. All 216 triangle
inequalities pass. A false factor-three certificate cannot cover `16/5` and
exits 1.

Run `27db2d76-b359-4eaf-a1f0-d63b52fabc2d`, Git
`dc7b9e4f1dc7fef11078feec42fb6622acc479ee`: derivation and checker exit 0,
control exit 1. Runtime 14.162542 seconds; 20-second local job; estimated one
core, eight logical host cores exposed, numerical threads fixed to one. Seed
policy: deterministic proof arithmetic and exhaustive metric checks, no RNG.

## Files and limitations

[Derivation](/repro/claims/claim_3/verify_derivation.py),
[independent checker](/repro/claims/claim_3/independent_check.py),
[runner](/repro/claims/claim_3/run_claim.py),
[contract](/evidence/claim_3/claim_contract.json),
[source audit](/evidence/claim_3/source_audit.md),
[method](/evidence/claim_3/method.md),
[raw JSON](/evidence/claim_3/raw_results.json),
[checker output](/evidence/claim_3/checker_output.txt),
[control output](/evidence/claim_3/negative_control_output.txt), and
[limitations](/evidence/claim_3/limitations.md).

Confidence is MEDIUM because Lemma 4.2's internal concentration inequalities
are reconstructed rather than formalized in a proof assistant.
