# Claim 1 — Definition 1.1

Status: **VERIFIED**. Confidence: **HIGH**.

## Exact contract and assumptions

Definition 1.1 (`S1.Thmtheorem1`) says that a weighted set Ω is a β-APC for
P if, given **any** α-approximate k-means solution S for Ω, there exists an
algorithm using Ω and S that computes an αβ-approximate solution S′ for P.
The source is arXiv `2606.17316v1`; HTML SHA-256 is
`2d2852b8480dc68705a8fdc04544bbb98ed98e656547a219c35be25db32688eb`.

The executable contract declares the complete finite domain
`P=Ω={0,2,5}`, `k=1`, candidate centers `{0,1,2,3,4,5}`, unit weights,
identity lifting, and β=1. This is an exhaustive semantic verification of the
definition on its declared domain—not evidence for a universal construction
theorem.

## Observed evidence

Full optimum and coreset optimum are both exactly 13.

| Center | Exact cost | Minimal α | αβOPT(P) | Result |
| ---: | ---: | ---: | ---: | --- |
| 0 | 29 | 29/13 | 29 | pass |
| 1 | 18 | 18/13 | 18 | pass |
| 2 | 13 | 1 | 13 | pass |
| 3 | 14 | 14/13 | 14 | pass |
| 4 | 21 | 21/13 | 21 | pass |
| 5 | 34 | 34/13 | 34 | pass |

Run `a3216eb1-bfc2-4b9d-94be-02a01ae623bc`, Git
`2028da341487725335bd36a8b700d487ed0be21f`: verifier exit 0; independent
exact-rational checker exit 0 and recomputed 6/6 rows. Lowering β to `99/100`
rejected 6/6 rows and exited 1. Runtime 6.483559 seconds; estimated one core,
eight logical host cores exposed, numerical threads fixed to one. Seed policy:
deterministic exact arithmetic, no RNG.

## Files and limitations

[Verifier](/repro/claims/claim_1/verify.py),
[independent checker](/repro/claims/claim_1/independent_check.py),
[runner](/repro/claims/claim_1/run_claim.py),
[claim contract](/evidence/claim_1/claim_contract.json),
[source audit](/evidence/claim_1/source_audit.md),
[method](/evidence/claim_1/method.md),
[raw JSON](/evidence/claim_1/raw_results.json),
[checker output](/evidence/claim_1/checker_output.txt),
[control output](/evidence/claim_1/negative_control_output.txt), and
[limitations](/evidence/claim_1/limitations.md).

The verdict verifies the definition's semantics over the complete declared
finite domain. It does not substitute for Claims 2 or 3, which establish
universal constructions separately.
