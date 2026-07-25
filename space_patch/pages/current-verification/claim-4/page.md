# Claim 4 — Sensitivity concentration

Status: **FALSIFIED**. Confidence: **HIGH**.

## Exact contract and assumptions

Theorem 2.2 (`S2.Thmtheorem2`) states that one absolute `C>0` works for every
finite family of N k-center solutions and every `ε,δ∈(0,1)` when

`m=Cε^-2(k log(k/δ)+log N)`.

No additive sample floor or restriction keeping δ away from one appears in
the statement. The counterexample implements Algorithm 1 exactly and even
gives the theorem the favorable integer interpretation `ceil(m)`.

## Counterexample and observed evidence

Take the two-point metric `P=X={0,1}`, `k=N=1`, approximate solution
`A={0}`, query family `{{0}}`, and `ε=1/4`. Algorithm 1 gives exact
probabilities `μ(0)=1/4`, `μ(1)=3/4`. With one sample:

| Sample | Probability | Weighted query cost | Full cost | Relative error | Preserved? |
| ---: | ---: | ---: | ---: | ---: | --- |
| 0 | 1/4 | 0 | 1 | 1 | no |
| 1 | 3/4 | 4/3 | 1 | 1/3 | no |

For every proposed `C>0`, choose
`δ_C=exp(-ε²/(2C))`. Then `0<δ_C<1`, the real sample expression is `1/2`,
and its ceiling is one. Actual success probability is zero, while the theorem
requires `1-δ_C>0`. This satisfies every stated assumption and contradicts
the universal quantifier.

Run `5a520eba-7553-472a-bc02-2c4ea6376e22`, Git
`1f7395e8958a99f5ae9d3f383a42bd803131a13e`: counterexample verifier and
independent exhaustive checker exit 0. Changing ε to `1/2` makes one outcome
acceptable, so the counterexample is correctly rejected and the control
exits 1. Runtime 6.193536 seconds; estimated one core, eight logical host
cores exposed, numerical threads fixed to one. Seed policy: every sampling
outcome is exhausted exactly, so no RNG is used.

## Files and limitations

[Counterexample](/repro/claims/claim_4/verify_counterexample.py),
[independent checker](/repro/claims/claim_4/independent_check.py),
[runner](/repro/claims/claim_4/run_claim.py),
[contract](/evidence/claim_4/claim_contract.json),
[source audit](/evidence/claim_4/source_audit.md),
[method](/evidence/claim_4/method.md),
[raw JSON](/evidence/claim_4/raw_results.json),
[checker output](/evidence/claim_4/checker_output.txt),
[control output](/evidence/claim_4/negative_control_output.txt), and
[limitations](/evidence/claim_4/limitations.md).

This does not contradict a corrected version with an additive floor,
`log(2k/δ)`, or a bounded failure-probability domain.
