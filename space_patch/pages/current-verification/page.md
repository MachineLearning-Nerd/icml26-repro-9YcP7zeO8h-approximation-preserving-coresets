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

Historical notice: the old “Verification run” page is preserved unchanged and
is labeled here as **Historical rejected baseline**. It is superseded by the
current verifier.

## Visibility matrix

| Claim | Canonical page | Code visible | Data inline | Raw link | Checker | Control | Exact claim tested | Reviewer verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Current claim status | Yes | Yes | `evidence/claim_1/raw_results.json` | Yes | Yes | Yes | VERIFIED |
| 2–6 | Not yet built | No | No | No | No | No | No | BLOCKED |
