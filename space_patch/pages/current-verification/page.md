# Current claim status

## Claim 1 — Definition 1.1

Status: **VERIFIED** for the definition's exact semantics.

Exact source statement: a weighted set Ω is a β-APC for P if, for every
α-approximate k-means solution S on Ω, an algorithm using Ω and S computes an
αβ-approximate solution S′ for P.

Source: arXiv `2606.17316v1`, Definition 1.1, anchor
`S1.Thmtheorem1`; HTML SHA-256
`2d2852b8480dc68705a8fdc04544bbb98ed98e656547a219c35be25db32688eb`.

The committed verifier exhausted all six candidate centers in its declared
finite domain using exact rational arithmetic, checks the smallest admissible
α for each center, and therefore covers every larger α by monotonicity. A
separate implementation recomputes all costs. The negative control lowers β
from `1` to `99/100` and must exit nonzero.

Observed result from run `a3216eb1-bfc2-4b9d-94be-02a01ae623bc`, Git SHA
`2028da341487725335bd36a8b700d487ed0be21f`:

| Center | Exact cost | Minimal α | αβOPT(P) | Result |
| ---: | ---: | ---: | ---: | --- |
| 0 | 29 | 29/13 | 29 | pass |
| 1 | 18 | 18/13 | 18 | pass |
| 2 | 13 | 1 | 13 | pass |
| 3 | 14 | 14/13 | 14 | pass |
| 4 | 21 | 21/13 | 21 | pass |
| 5 | 34 | 34/13 | 34 | pass |

Independent checker: exit 0, 6/6 rows recomputed. Negative control
`beta=99/100`: exit 1, 6/6 rows rejected. Runtime: 6.483559 seconds;
estimated cores: 1; local host allocation: 8 logical cores with numerical
threads fixed to 1.

Canonical command:

```bash
uv run --frozen python repro/src/verify_coresets.py
```

Environment: CPython 3.12.11 and NumPy 2.3.2 from the committed `uv.lock`.

## Claim 4 — Theorem 2.2

Status: **FALSIFIED** for the theorem exactly as quantified.

The theorem says that for one absolute `C>0`, every
`epsilon,delta in (0,1)` is covered by
`m=C epsilon^-2(k log(k/delta)+log N)`. It contains no additive sample floor
or restriction keeping `delta` away from one.

Use the two-point line `P=X={0,1}`, `k=N=1`, the optimal approximate solution
`A={0}`, query family `{{0}}`, and `epsilon=1/4`. Algorithm 1 gives exact
sampling probabilities `mu(0)=1/4`, `mu(1)=3/4`. With one sample, the two
possible relative errors are exactly `1` and `1/3`; both exceed `1/4`, so the
success probability is exactly zero.

For every proposed `C>0`, select
`delta_C=exp(-epsilon^2/(2C))`. Then `0<delta_C<1` and the theorem's real
sample expression is exactly `1/2`; even the theorem-favorable ceiling gives
`m=1`. The required success probability is `1-delta_C>0`, contradicting the
exhaustive zero.

Run `5a520eba-7553-472a-bc02-2c4ea6376e22`, Git SHA
`1f7395e8958a99f5ae9d3f383a42bd803131a13e`: verifier exit 0, independent
checker exit 0, and the `epsilon=1/2` control exit 1. Runtime: 6.193536
seconds; one estimated core; local host exposed eight logical cores with
numerical threads fixed to one.

This does not challenge a corrected theorem with an additive sample floor,
`log(2k/delta)`, or a bounded failure-probability domain.

## Claim 5 — Corollary 2.3

Status: **VERIFIED**, confidence: **MEDIUM**.

For the complete family of finite-metric `k`-center sets,
`N=binom(n,k)<=n^k` by the universal injection from sorted subsets to ordered
tuples. Therefore

`k log(k/delta)+log N <= 2k(log n+log delta^-1)`.

For `n>=2`, the `log n` term is bounded below by `log 2`, so the integer
ceiling and additive sample floor are absorbed into the absolute big-O
constant. The `n=1,k=1` case has one zero-cost query and admits the empty
strong coreset. Appendix A's far/close events contribute `delta/2` failure and
`epsilon/2` error each, giving the stated total by union and triangle bounds.

Run `c5ddd8d7-6322-4bc5-960c-f2eb85112b8d`, Git SHA
`cc3d3342676acf46134e97011d0dd494a915bf30`: derivation and independent
checker exit 0; the checker ran 32,895 exact integer diagnostics. Replacing
`n^k` by the false `n^(k-1)` bound failed first at `n=2,k=1` and exited 1.
Runtime: 11.115185 seconds; one estimated core; local host exposed eight
logical cores with numerical threads fixed to one.

The cited lower bound is Theorem 1 of arXiv `2202.12793v1`,
`Omega(k epsilon^-2 log n)`, under its explicit asymptotic parameter
conditions. Confidence is MEDIUM because the certificate does not formalize
every internal Bernstein inequality of Appendix Lemmas A.5/A.6.

## Claim 6 — Historical rejected interpretation

Status: **BLOCKED** pending a support-only proof audit.

The lower-bound proof counts only retained supports, then concludes that two
inputs have the same coreset. Definition 1.1 instead gives the lifting
algorithm a weighted set and imposes no weight-bit restriction.

Rank each nonempty input subset of a finite metric and store `rank(P)+1` as
the positive integer weight on its least point. Every finite-α solution on
this one-point coreset is the retained point, because its optimum is zero.
A uniform decoder recovers `P` from the weight and returns a canonical exact
optimum. This is a one-point 1-APC for every nonempty finite instance, contrary
to an unbounded lower bound for β below four.

This is not a valid falsification in context. Section 4.2 explicitly restricts
the lower-bound summary to retained input points, so the informative weight
violates the local model. The run below is preserved only as a rejected
interpretation and model-ambiguity diagnostic.

The executable paper-style metric used two inputs with the same retained
support `p0` and weights one and two. Both decoded solutions had full cost and
optimum exactly three. All 343 triangle inequalities passed. Run
`bcced51d-75b7-40b1-a78d-a3c4cdb33beb`, Git SHA
`e831a86cef4348b80ce6dc5e45961198800b22e4`: verifier and independent checker
exit 0. Erasing the weight made the second solution cost nine versus optimum
three, ratio three, and the control exited 1. Runtime: 6.805413 seconds;
one estimated core; local host exposed eight logical cores with numerical
threads fixed to one.

Historical notice: the old “Verification run” page is preserved unchanged and
is labeled here as **Historical rejected baseline**. It is superseded by the
current verifier.

## Visibility matrix

| Claim | Canonical page | Code visible | Data inline | Raw link | Checker | Control | Exact claim tested | Reviewer verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Current claim status | Yes | Yes | `evidence/claim_1/raw_results.json` | Yes | Yes | Yes | VERIFIED |
| 4 | Current claim status | Yes | Yes | `evidence/claim_4/raw_results.json` | Yes | Yes | Yes | FALSIFIED |
| 5 | Current claim status | Yes | Yes | `evidence/claim_5/raw_results.json` | Yes | Yes | Yes | VERIFIED |
| 6 | Historical rejected interpretation | Yes | Yes | `evidence/claim_6/raw_results.json` | Yes | Yes | No—violates support-only scope | BLOCKED |
| 2, 3 | Not yet built | No | No | No | No | No | No | BLOCKED |
