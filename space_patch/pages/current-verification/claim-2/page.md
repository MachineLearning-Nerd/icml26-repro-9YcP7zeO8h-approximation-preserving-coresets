# Claim 2 — Euclidean APC

Status: **VERIFIED**. Confidence: **MEDIUM**.

## Exact contract and assumptions

Theorems 1.2 and 3.1 (`S1.Thmtheorem2`, `S3.Thmtheorem1`) state that for
every finite `P⊂R^d`, valid k, and accuracy ε, a randomized Algorithm 2
constructs a `(1+ε)`-APC of size `Õ(kε^-3)`. Given any α-approximate
solution on it, randomized Algorithm 3 runs in time polynomial in the coreset
size and returns an `α(1+ε)` solution with constant probability.

The certificate implements the exact named structure: a strong SENSAMPLE
coreset Ω′, a second SENSAMPLE coreset Ω, the complete witness family of
means, and weighted subset-mean lifting. Natural integer rounding is made
explicit as `ceil(3/η)` samples and `ceil(log_3(3k))` repetitions.

## Proof certificate and observed evidence

Run the construction internally at `η=ε/5`. The five transfer inequalities
give

`cost(P,S′) ≤ α (1+η)^2/(1-η) OPT(P) ≤ α(1+ε)OPT(P)`.

If `|Ω′|=B=poly(k,η^-1)`, then
`|M|≤B^ceil(3/η)`, `|F|≤|M|^k`, and
`log(|F|+1)=O(kη^-1 log(k/η))`. Theorem 2.2's applicable nonboundary regime
therefore yields `Õ(kη^-3)=Õ(kε^-3)` points.

For a weighted cluster, s normalized-weight iid samples have expected excess
one-center cost `OPT/s`. Markov gives one-trial failure at most
`1/(sη)≤1/3`; the repetitions make the k-cluster union bound at most `1/3`.

Run `fa50e8ce-067b-4fcf-913c-70db555791c1`, Git
`9c772cc75efab8fc52547b16dcb0d796131c5132`: independent checker exit 0,
4,096 exact rational factor cases, and k=1 through 4,096. Removing one
repetition made the probability certificate false and exited 1. Job duration
35 seconds; internal cumulative runtime 23.534211 seconds; estimated one
core, eight logical host cores exposed, numerical threads fixed to one. Seed
policy: deterministic proof arithmetic, no RNG.

## Files and limitations

[Derivation](/repro/claims/claim_2/verify_derivation.py),
[independent checker](/repro/claims/claim_2/independent_check.py),
[runner](/repro/claims/claim_2/run_claim.py),
[contract](/evidence/claim_2/claim_contract.json),
[source audit](/evidence/claim_2/source_audit.md),
[method](/evidence/claim_2/method.md),
[raw JSON](/evidence/claim_2/raw_results.json),
[checker output](/evidence/claim_2/checker_output.txt),
[control output](/evidence/claim_2/negative_control_output.txt), and
[limitations](/evidence/claim_2/limitations.md).

Confidence is MEDIUM because source concentration lemmas are independently
reconstructed but not proof-assistant formalized. Claim 4's small-budget
counterexample does not enter this invocation: δ is fixed constant and the
positive family-size term keeps the budget away from zero.
