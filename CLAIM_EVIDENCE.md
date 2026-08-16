# Claim-to-evidence ledger

This ledger explains how each result is produced, where the code and raw evidence live, and the boundary of the verdict. The authoritative machine-readable summary is [claims.json](claims.json). The frozen evaluator-facing pages provide a second readable presentation under [space_patch/pages/current-verification/](space_patch/pages/current-verification/).

## Common production pipeline

~~~text
paper statement and source anchor
        |
        v
claim contract and acceptance conditions
        |
        v
claim verifier / derivation / counterexample
        |
        v
raw JSON + human-readable run record
        |
        v
independent checker recomputes the certificate
        |
        v
negative control must fail
        |
        v
repro/src/verify_coresets.py cumulative verdict
        |
        v
space_patch/pages/current-verification/ publication surface
~~~

All six current claim paths use deterministic exact arithmetic or exhaustive finite enumeration. The historical baseline is run separately and is never counted as a theorem proof.

## C1 — Definition 1.1: APC semantics

- Paper contract: a weighted set Omega is a beta-APC when every alpha-approximate solution on Omega can be lifted, using Omega and that solution, to an alpha-beta solution on P.
- Primary verifier: repro/claims/claim_1/verify.py.
- Runner: repro/claims/claim_1/run_claim.py.
- Independent checker: repro/claims/claim_1/independent_check.py.
- Declared witness: P = Omega = {0, 2, 5}, k = 1, unit weights, candidate centers {0, 1, 2, 3, 4, 5}, identity lift, beta = 1.
- Evidence: six of six candidate centers are recomputed exactly; full and coreset optima are both 13.
- Control: beta = 99/100 must make the verifier exit nonzero.
- Verdict: VERIFIED, high confidence within the complete declared finite domain.
- Boundary: this validates the definition's semantics, not either asymptotic construction theorem.

Evidence files:

- .openresearch/artifacts/claim_1/claim_contract.json
- .openresearch/artifacts/claim_1/raw_results.json
- .openresearch/artifacts/claim_1/checker_output.txt
- .openresearch/artifacts/claim_1/negative_control_output.txt
- .openresearch/artifacts/claim_1/method.md
- .openresearch/artifacts/claim_1/limitations.md

## C2 — Theorem 1.2 / 3.1: Euclidean APC

- Paper contract: Algorithms 2 and 3 yield a randomized Euclidean (1+epsilon)-APC of soft-O(k epsilon^-3) size with constant-probability lifting.
- Primary verifier: repro/claims/claim_2/verify_derivation.py.
- Runner: repro/claims/claim_2/run_claim.py.
- Independent checker: repro/claims/claim_2/independent_check.py.
- Proof path: internal accuracy eta = epsilon/5; reconstruct both sensitivity-sampling passes, count the complete means and solution witnesses, derive the weighted subset-mean probability, and check the five-link transfer chain.
- Evidence: 4,096 exact rational factor cases, 4,096 probability-k cases, witness-count checks, and the weighted subset-mean identity.
- Control: remove one lifting repetition; the probability certificate must become invalid and exit nonzero.
- Verdict: VERIFIED, medium confidence.
- Boundary: source concentration lemmas are reconstructed and independently checked, not formalized in a proof assistant.

Evidence files:

- .openresearch/artifacts/claim_2/claim_contract.json
- .openresearch/artifacts/claim_2/raw_results.json
- .openresearch/artifacts/claim_2/checker_output.txt
- .openresearch/artifacts/claim_2/negative_control_output.txt
- .openresearch/artifacts/claim_2/method.md
- .openresearch/artifacts/claim_2/limitations.md

## C3 — Theorem 1.3 / 4.1: arbitrary-metric APC

- Paper contract: iterative sensitivity downsampling and nearest-support lifting yield a soft-O(k epsilon^-2) APC with factor 4 + epsilon for every finite metric.
- Primary verifier: repro/claims/claim_3/verify_derivation.py.
- Runner: repro/claims/claim_3/run_claim.py.
- Independent checker: repro/claims/claim_3/independent_check.py.
- Proof path: reconstruct the six-link APC chain from Lemmas 4.2 and 4.3; set eta = epsilon/(8+epsilon); check the iterated accuracy/failure series and the final size expression.
- Evidence: 8,128 exact rational epsilon cases, 216 triangle inequalities on a six-point star, and the exact star lift ratio 16/5.
- Control: replace the nearest-support factor four with factor three; the star witness must fail.
- Verdict: VERIFIED, medium confidence.
- Boundary: the internal concentration inequalities are reconstructed rather than proof-assistant formalized.

Evidence files:

- .openresearch/artifacts/claim_3/claim_contract.json
- .openresearch/artifacts/claim_3/raw_results.json
- .openresearch/artifacts/claim_3/checker_output.txt
- .openresearch/artifacts/claim_3/negative_control_output.txt
- .openresearch/artifacts/claim_3/method.md
- .openresearch/artifacts/claim_3/limitations.md

## C4 — Theorem 2.2: sensitivity-sampling concentration

- Paper contract: one absolute C should give simultaneous 1 plus-or-minus epsilon preservation for every finite solution family and every epsilon, delta in (0,1) at the stated sample budget.
- Primary verifier: repro/claims/claim_4/verify_counterexample.py.
- Runner: repro/claims/claim_4/run_claim.py.
- Independent checker: repro/claims/claim_4/independent_check.py.
- Counterexample path: P = X = {0, 1}, k = N = 1, query family {{0}}, epsilon = 1/4, and the theorem-prescribed rounded sample count m = 1. All two sampling outcomes are enumerated exactly.
- Evidence: both outcomes violate the required relative-error interval, so success probability is exactly zero. For every C > 0, delta_C = exp(-epsilon^2/(2C)) lies strictly between zero and one, so the theorem requires positive success.
- Control: epsilon = 1/2 on the same instance is not accepted as a counterexample.
- Verdict: FALSIFIED, high confidence for the literal unqualified statement.
- Boundary: this result motivates a corrected theorem boundary; it does not test a revised theorem with an additive sample floor or a restricted delta range.

Evidence files:

- .openresearch/artifacts/claim_4/claim_contract.json
- .openresearch/artifacts/claim_4/raw_results.json
- .openresearch/artifacts/claim_4/checker_output.txt
- .openresearch/artifacts/claim_4/negative_control_output.txt
- .openresearch/artifacts/claim_4/method.md
- .openresearch/artifacts/claim_4/limitations.md

## C5 — Corollary 2.3: finite-metric strong coreset

- Paper contract: sensitivity sampling gives a strong coreset of soft-O(k epsilon^-2(log n + log delta^-1)) size for finite n-point metrics.
- Primary verifier: repro/claims/claim_5/verify_derivation.py.
- Runner: repro/claims/claim_5/run_claim.py.
- Independent checker: repro/claims/claim_5/independent_check.py.
- Proof path: derive the complete query-family count N = binom(n,k) <= n^k, handle integer rounding and n = 1, and reconstruct the close/far probability/error composition from Appendix A.
- Evidence: 32,895 exact integer cardinality diagnostics, 8,255 generator diagnostics, and a matching lower-bound source-condition check.
- Control: replace n^k with the false n^(k-1) bound; the first failure is n = 2, k = 1.
- Verdict: VERIFIED, medium confidence.
- Boundary: analytic Bernstein steps are represented as an auditable proof DAG, not formalized in a proof assistant.

Evidence files:

- .openresearch/artifacts/claim_5/claim_contract.json
- .openresearch/artifacts/claim_5/raw_results.json
- .openresearch/artifacts/claim_5/checker_output.txt
- .openresearch/artifacts/claim_5/negative_control_output.txt
- .openresearch/artifacts/claim_5/method.md
- .openresearch/artifacts/claim_5/limitations.md

## C6 — Theorem 4.6: support-only lower bound

- Paper contract: for each fixed beta below four, a finite metric family requires Omega(log N / log log N) retained input points for a uniform support-only beta-APC lift.
- Primary verifier: repro/claims/claim_6_current/verify_derivation.py.
- Runner: repro/claims/claim_6_current/run_claim.py.
- Independent checker: repro/claims/claim_6_current/independent_check.py.
- Proof path: read the Section 4.2 support-only model, set tau = (4 - beta)/6, calibrate the cross-center and data-center barriers, apply the packing/counting argument, and invert N = exp(Theta(sqrt(n) log n)).
- Evidence: beta = 7/2, a 25-point metric, all 15,625 triangle inequalities, all 25 possible outputs, minimax ratio 11/3, and 6,240 exact beta cases.
- Control: use a loose overlap family; its minimax ratio is 5/2 and does not block beta = 7/2.
- Verdict: VERIFIED, medium confidence.
- Boundary: the earlier unrestricted-weight route is retained only as a rejected interpretation because it violates the local Section 4.2 support-only assumption; the packing lemma's hidden constant is reconstructed, not proof-assistant formalized.

Evidence files:

- .openresearch/artifacts/claim_6_current/claim_contract.json
- .openresearch/artifacts/claim_6_current/raw_results.json
- .openresearch/artifacts/claim_6_current/checker_output.txt
- .openresearch/artifacts/claim_6_current/negative_control_output.txt
- .openresearch/artifacts/claim_6_current/method.md
- .openresearch/artifacts/claim_6_current/limitations.md
- .openresearch/artifacts/claim_6/claim_contract.json (historical rejected interpretation)

## Independent verification rule

A claim is not marked VERIFIED merely because its primary verifier exits zero. The current package requires a separate checker and a deliberately invalid control that exits nonzero. The current cumulative command and evaluator-surface regression are the two repository-level gates:

~~~bash
uv run --frozen python repro/src/verify_coresets.py
python3 repro/src/verify_release_surface.py
~~~
