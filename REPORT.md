# Scoped reproduction report

## Final verdict

`MIXED_RESULTS` — five paper-anchored contracts are supported by scoped proof
certificates and independent checkers, while the literal Theorem 2.2 contract
is falsified by an exact assumption-satisfying counterexample.

| Claim | Verdict | Evidence boundary |
| --- | --- | --- |
| C1 | `VERIFIED` (high) | Exact APC semantics on the complete declared finite domain. |
| C2 | `VERIFIED` (medium) | Euclidean APC factor, witness-count, probability, and lifting certificates. |
| C3 | `VERIFIED` (medium) | Arbitrary-metric APC chain and factor-four mechanism certificate. |
| C4 | `FALSIFIED` (high) | Exact two-point counterexample to the literal unqualified concentration statement. |
| C5 | `VERIFIED` (medium) | Finite-metric strong-coreset cardinality and proof-DAG certificate. |
| C6 | `VERIFIED` (medium) | Support-only lower-bound certificate and finite minimax witness. |

## What the evidence establishes

Each claim has a contract, raw result, independent checker, negative control,
source anchor, and limitation record under `.openresearch/artifacts/`. The
current branch surfaces preserve the claim-specific certificate work and the
evaluator-facing cumulative release.

## What remains outside scope

The Adult, MNIST, and CoverType experiments, clustering/runtime comparisons,
the inaccessible official implementation, and a proof-assistant formalization
of every analytic lemma are not reproduced here. The C4 counterexample is
scoped to the theorem exactly as printed; it is not silently applied to the
restricted concentration regimes used by C2 and C3.

## Publication gate

`publication_allowed` is `false` for a complete paper-level reproduction.
The repository is suitable as a transparent, claim-by-claim proof-certificate
audit with explicit verified and falsified scopes.
