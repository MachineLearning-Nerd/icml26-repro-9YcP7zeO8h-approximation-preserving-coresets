# Claim 5 — Finite-metric strong coreset

Status: **VERIFIED**. Confidence: **MEDIUM**.

## Exact contract and assumptions

Corollary 2.3 (`S2.Thmtheorem3`) quantifies over every finite n-point metric,
valid k, and `ε,δ∈(0,1)`: sensitivity sampling gives a strong coreset of size
`O(kε^-2(log n+log δ^-1))`, hence `O(kε^-2 log n)` at constant success
probability. The matching lower-bound statement is scoped to Theorem 1 of
arXiv `2202.12793v1` and its explicit asymptotic conditions.

## Proof certificate and observed evidence

The complete family of k-center sets has `N=binom(n,k)≤n^k`, by injecting
sorted k-subsets into ordered k-tuples. Therefore

`k log(k/δ)+log N ≤ 2k(log n+log δ^-1)`.

For `n≥2`, `log n≥log 2`, so integer rounding is absorbed into the big-O
constant. At `n=k=1`, every cost is zero and the empty weighted set is a
strong coreset. Appendix A's close/far branches contribute `ε/2` error and
`δ/2` failure each, closing the stated proof DAG.

Run `c5ddd8d7-6322-4bc5-960c-f2eb85112b8d`, Git
`cc3d3342676acf46134e97011d0dd494a915bf30`: derivation exit 0; independent
checker exit 0 over 32,895 integer pairs. Replacing `n^k` with the false
`n^(k-1)` bound fails beginning at `n=2,k=1` and exits 1. Runtime 11.115185
seconds; estimated one core, eight logical host cores exposed, numerical
threads fixed to one. Seed policy: deterministic proof arithmetic, no RNG.

## Files and limitations

[Derivation](/repro/claims/claim_5/verify_derivation.py),
[independent checker](/repro/claims/claim_5/independent_check.py),
[runner](/repro/claims/claim_5/run_claim.py),
[contract](/evidence/claim_5/claim_contract.json),
[source audit](/evidence/claim_5/source_audit.md),
[method](/evidence/claim_5/method.md),
[raw JSON](/evidence/claim_5/raw_results.json),
[checker output](/evidence/claim_5/checker_output.txt),
[control output](/evidence/claim_5/negative_control_output.txt), and
[limitations](/evidence/claim_5/limitations.md).

Confidence is MEDIUM because Appendix A's Bernstein steps are reconstructed
as an auditable proof DAG rather than proof-assistant formalized.
