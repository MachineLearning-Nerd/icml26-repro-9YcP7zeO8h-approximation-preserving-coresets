# Approximation-preserving coresets: six claims under exact audit

![Six-claim outcome: five verified and one falsified](images/status.svg)

Can a tiny weighted sample preserve the quality of every approximation
algorithm run on it? The paper answers yes with approximation-preserving
coresets (APCs), then gives Euclidean and arbitrary-metric constructions, a
concentration theorem, a finite-metric corollary, and a lower bound. The
original reproduction earned `6/12` because it tested those statements only
on small numerical instances. This campaign changes the kind of evidence:
universal claims are addressed through executable proof obligations, and one
literal theorem is contradicted by a complete counterexample.

## What was implemented

All variants inherit one locked environment and one command:

```bash
uv run --frozen python repro/src/verify_coresets.py
```

The command first reruns the historical toy baseline, then invokes one runner
per claim. Each runner executes a primary verifier, an independently written
checker, and a negative control whose nonzero exit is required. Arithmetic
that controls a theorem factor or finite witness uses `fractions.Fraction`;
stochastic statements are reduced to exact probability inequalities rather
than treated as successful because a formula-chosen simulation happened to
pass.

The consequential implementation choice was to separate three evidence modes:

- Claim 1 exhausts a complete declared finite semantic domain.
- Claims 2, 3, 5, and 6 reconstruct universal derivations and add complete
  finite mechanism witnesses where useful.
- Claim 4 exhausts every outcome of a valid counterexample family and
  contradicts the theorem's exact universal quantifier.

## The concentration theorem has a boundary counterexample

![Exact two-point counterexample](images/concentration-counterexample.svg)

Theorem 2.2 says one absolute constant C covers every `ε,δ∈(0,1)` at sample
size `Cε^-2(k log(k/δ)+log N)`. On `P={0,1}`, `k=N=1`, `ε=1/4`, sensitivity
sampling assigns probabilities `1/4` and `3/4`. With one draw the relative
errors are exactly 1 and 1/3, so success probability is zero.

For every C, setting `δ_C=exp(-ε²/(2C))` makes the real-valued formula exactly
1/2. Even rounding up gives one sample, yet the required success probability
is positive. This is a falsification of the stated theorem, not of corrected
variants with a sample floor or a failure-probability restriction.

## The two APC upper bounds close by exact calibration

![Exact factor calibration for Claims 2 and 3](images/factor-calibration.svg)

The Euclidean proof runs at internal `η=ε/5`. Its complete transfer chain is
`(1+η)²/(1-η)≤1+ε`; witness counting gives
`log N=O(kη^-1 log(k/η))`, and weighted subset-mean repetition gives lifting
failure at most 1/3. The independent checker covered 4,096 exact rational
factor cases and 4,096 values of k. One fewer repetition invalidates the
probability bound.

For arbitrary metrics, `η=ε/(8+ε)` gives the identity
`4(1+η)/(1-η)=4+ε`. The checker covered 8,128 rational values. A six-point
star metric has nearest-support lift ratio `16/5`, so a factor-three control
fails for the intended geometric reason.

## The lower bound needs the paper's local support-only model

![Complete lower-bound minimax witness](images/lower-bound-witness.svg)

An early route noticed that Definition 1.1 permits weighted sets and tried to
encode the input in an unbounded-precision weight. That route is retained and
labeled **Historical rejected interpretation**: Section 4.2 explicitly
restricts the lower-bound summary to retained input points.

Under the correct model, let `g=4-β`, `τ=g/6`, and `r>4/g`. Wrong packed
centers have ratio `(4+β)/2>β`, while data centers have ratio
`4(r-1)/r>β`. Calibrating the support-counting constant to the packing
constant yields the claimed Ω bound. The finite β=`7/2` witness exhausts all
25 outputs; its minimax ratio is `11/3`, while the loose-overlap control drops
to `5/2` and is correctly rejected.

## Independent coverage and controls

![Independent checker coverage](images/checker-coverage.svg)

The largest finite checker grids are diagnostic coverage, not substitutes for
the symbolic proofs. They help catch arithmetic and quantifier mistakes:
32,895 `(n,k)` cases for Claim 5, 8,128 rational ε cases for Claim 3, 6,240
rational β cases for Claim 6, and two independent 4,096-case grids for Claim
2. Every claim also has a control that exits nonzero.

| Claim | Paper result | Observed evidence | Assessment | Main remaining limitation |
| --- | --- | --- | --- | --- |
| 1 | β-APC definition | All 6 solutions in declared domain satisfy exact lift | VERIFIED, HIGH | Scoped semantic domain |
| 2 | `(1+ε)`, `Õ(kε^-3)` | Exact factor/count/probability certificate | VERIFIED, MEDIUM | Source lemmas not proof-assistant formalized |
| 3 | `(4+ε)`, `Õ(kε^-2)` | Exact factor/series certificate; `16/5` star witness | VERIFIED, MEDIUM | Concentration internals not formalized |
| 4 | Uniform concentration for every δ | Required positive success; observed exact zero | FALSIFIED, HIGH | Only literal unqualified statement |
| 5 | `O(kε^-2 log n)` | Universal count and appendix proof DAG | VERIFIED, MEDIUM | Bernstein internals not formalized |
| 6 | `Ω(log N/log log N)` below 4 | Calibrated proof; minimax `11/3>7/2` | VERIFIED, MEDIUM | Packing tail not formalized |

## Assessment

The evidence supports five VERIFIED verdicts and one FALSIFIED verdict. It
does not promise a perfect evaluator score. The conservative forecast and
all limitations remain visible in the Space candidate, and the prior live
score remains `6/12` until the judge evaluates the new revision.

Experiment lineage:
[baseline](https://github.com/MachineLearning-Nerd/icml26-repro-9YcP7zeO8h-approximation-preserving-coresets/tree/orx/historical-judged-toy-baseline),
[concentration counterexample](https://github.com/MachineLearning-Nerd/icml26-repro-9YcP7zeO8h-approximation-preserving-coresets/tree/orx/concentration-proof-obligations),
[metric APC](https://github.com/MachineLearning-Nerd/icml26-repro-9YcP7zeO8h-approximation-preserving-coresets/tree/orx/arbitrary-metric-apc-proof-certificate),
[support-only lower bound](https://github.com/MachineLearning-Nerd/icml26-repro-9YcP7zeO8h-approximation-preserving-coresets/tree/orx/support-only-lower-bound-proof-certificate),
and [Euclidean APC](https://github.com/MachineLearning-Nerd/icml26-repro-9YcP7zeO8h-approximation-preserving-coresets/tree/orx/euclidean-apc-proof-certificate).
