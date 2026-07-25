# Claim 6 — Support-only lower bound

Status: **VERIFIED**. Confidence: **MEDIUM**.

## Exact contract and assumptions

Theorem 4.6 (`S4.Thmtheorem6`), read with the opening model paragraph of
Section 4.2, states: for every fixed `1≤β<4`, some finite N-point metric
requires `Ω(log N/log log N)` retained input points for a uniform
support-only β-APC lift. The summary in this lower-bound section consists only
of retained input points; unrestricted informative weights are outside its
model.

## Proof certificate and observed evidence

Let `g=4-β`, choose packing intersection parameter `τ=g/6`, and take
`r>4/g`. A wrong packed center has ratio

`4-3τ=(4+β)/2>β`,

while any data-point center has ratio `4(r-1)/r>β`. Lemma 4.5 supplies
`exp(γr log(n/r))` packed inputs. For support size `s≤cr`, choosing c
sufficiently small relative to γ makes the number of possible supports
strictly smaller than the packing. Two inputs collide, and a uniform
support-only lift must return the same output. With `r=sqrt(n)`,
`N=exp(Θ(sqrt(n)log n))`, hence `r=Θ(log N/log log N)`.

The complete finite witness sets `β=7/2`, `r=12`, and intersection one. Its
25-point metric passes all 15,625 triangle inequalities. Every possible
output is enumerated; the minimum worst-input ratio is `11/3>7/2`.

Run `239a23fe-7e6e-4a1c-8cd1-2257e0df7e20`, Git
`010147e687b906efcc794a8f3252dc0369491c02`: derivation and independent
checker exit 0; 6,240 exact β cases checked. The loose-overlap control has
intersection six and minimax ratio `5/2≤7/2`, so it exits 1. Job duration 20
seconds; estimated one core, eight logical host cores exposed, numerical
threads fixed to one. Seed policy: deterministic proof arithmetic and complete
output enumeration, no RNG.

## Files, rejected route, and limitations

[Derivation](/repro/claims/claim_6_current/verify_derivation.py),
[independent checker](/repro/claims/claim_6_current/independent_check.py),
[runner](/repro/claims/claim_6_current/run_claim.py),
[contract](/evidence/claim_6_current/claim_contract.json),
[source audit](/evidence/claim_6_current/source_audit.md),
[method](/evidence/claim_6_current/method.md),
[raw JSON](/evidence/claim_6_current/raw_results.json),
[checker output](/evidence/claim_6_current/checker_output.txt),
[control output](/evidence/claim_6_current/negative_control_output.txt), and
[limitations](/evidence/claim_6_current/limitations.md).

The earlier weight-encoding route is preserved as
[Historical rejected interpretation](/evidence/claim_6/raw_results.json).
It is not the current verifier and is not a falsification because it violates
the Section 4.2 support-only model.

Confidence is MEDIUM because packing Lemma 4.5 is reconstructed and its hidden
constant is calibrated, but its hypergeometric-tail proof is not formalized
in a proof assistant.
